from __future__ import absolute_import
import logging, typing
from contextlib import contextmanager
import Event
from gui.battle_control.battle_constants import BATTLE_CTRL_ID
from gui.battle_control.controllers.hud_state import providers
from gui.battle_control.controllers.interfaces import IBattleController
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from typing import Any, Dict, Iterator, Type
_logger = logging.getLogger(__name__)

class HudStateController(IBattleController):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    _PROVIDERS = {'battle': providers.BattleStateProvider, 
       'overlays': providers.OverlaysStateProvider, 
       'notifications': providers.NotificationsStateProvider}

    def __init__(self):
        super(HudStateController, self).__init__()
        self.__state = {}
        self.__pendingDiff = {}
        self.__batchDepth = 0
        self.__isStarted = False
        self.__providers = {key:providerCls(self) for key, providerCls in self._PROVIDERS.items()}
        for provider in self.__providers.values():
            self.__state.update(provider.getDefaults())

        self.__eManager = Event.EventManager()
        self.onStateChanged = Event.Event(self.__eManager)

    def getControllerID(self):
        return BATTLE_CTRL_ID.HUD_STATE_CTRL

    def startControl(self, *args):
        self.__sessionProvider.onBattleSessionStart += self.__onBattleSessionStart
        self.__sessionProvider.onBattleSessionStop += self.__onBattleSessionStop

    def stopControl(self):
        self.__sessionProvider.onBattleSessionStart -= self.__onBattleSessionStart
        self.__sessionProvider.onBattleSessionStop -= self.__onBattleSessionStop
        self.__stopProviders()
        self.__eManager.clear()
        self.__providers.clear()

    def getState(self):
        return self.__state.copy()

    def get(self, field):
        return self.__state.get(field)

    def getProvider(self, key):
        return self.__providers.get(key)

    def update(self, fields):
        with self.batch():
            for field, value in fields.items():
                if field not in self.__state:
                    _logger.error('Unknown HUD state field %s. Add a provider that declares it', field)
                    continue
                if self.__state[field] != value:
                    self.__state[field] = value
                    self.__pendingDiff[field] = value

    @contextmanager
    def batch(self):
        self.__batchDepth += 1
        try:
            yield
        finally:
            self.__batchDepth -= 1
            if not self.__batchDepth and self.__pendingDiff:
                diff, self.__pendingDiff = self.__pendingDiff, {}
                self.onStateChanged(diff)

    def __onBattleSessionStart(self):
        if self.__isStarted:
            return
        self.__isStarted = True
        with self.batch():
            for provider in self.__providers.values():
                provider.start()

    def __onBattleSessionStop(self):
        self.__stopProviders()

    def __stopProviders(self):
        if not self.__isStarted:
            return
        self.__isStarted = False
        for provider in self.__providers.values():
            provider.stop()