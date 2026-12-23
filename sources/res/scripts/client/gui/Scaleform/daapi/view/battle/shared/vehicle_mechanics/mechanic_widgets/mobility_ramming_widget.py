from __future__ import absolute_import
import typing, CommandMapping
from cache import last_cached_method
from constants import ARENA_PERIOD
from events_containers.common.containers import ContainersListener
from events_handler import eventHandler
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import HotKeyData
from gui.Scaleform.daapi.view.meta.MobilityRammingWidgetMeta import MobilityRammingWidgetMeta
from gui.Scaleform.genConsts.MECHANICS_WIDGET_CONST import MECHANICS_WIDGET_CONST
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater import VehicleMechanicPassengerUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from helpers import dependency
from items.vehicle_mechanics_types import VehicleMechanicKeys
from skeletons.gui.battle_session import IBattleSessionProvider
from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
from gui.veh_mechanics.battle.updaters.hotkey_updaters import HotKeysViewUpdater
if typing.TYPE_CHECKING:
    from MobilityRammingController import MobilityRammingState
    from gui.veh_mechanics.battle.updaters.updaters_common import IViewUpdater

class MobilityRammingMechanicWidget(MobilityRammingWidgetMeta, ContainersListener, IMechanicStatesListenerLogic):
    _HOT_KEY_MAP = {CommandMapping.CMD_CM_SPECIAL_ABILITY: [
                                             HotKeyData(VehicleMechanicCommand.ACTIVATE.value, False)]}
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    @eventHandler
    def onStatePrepared(self, state):
        self.__invalidateState(state, isInstantly=True)

    @eventHandler
    def onStateObservation(self, state):
        self.__invalidateState(state)

    @eventHandler
    def onStateTick(self, state):
        self.__invalidateProgress(state.isActive, state.progress, state.timeLeft)

    def _populate(self):
        super(MobilityRammingMechanicWidget, self)._populate()
        arena = self.__sessionProvider.arenaVisitor.getArenaSubscription()
        if arena is not None:
            arena.onPeriodChange += self.__onArenaPeriodChange
            self.__onArenaPeriodChange(arena.period)
        return

    def _dispose(self):
        arena = self.__sessionProvider.arenaVisitor.getArenaSubscription()
        if arena is not None:
            arena.onPeriodChange -= self.__onArenaPeriodChange
        super(MobilityRammingMechanicWidget, self)._dispose()
        return

    def _getViewUpdaters(self):
        return [
         VehicleMechanicPassengerUpdater(VehicleMechanicKeys.MOBILITY_RAMMING, self),
         VehicleMechanicStatesUpdater(VehicleMechanicKeys.MOBILITY_RAMMING, self),
         HotKeysViewUpdater(list(self._HOT_KEY_MAP.keys()), self)]

    def __onArenaPeriodChange(self, arenaPeriod, *_):
        self.as_setAvailableS(arenaPeriod == ARENA_PERIOD.BATTLE)

    @staticmethod
    def __getDisplayState(state):
        if state.isActive:
            return MECHANICS_WIDGET_CONST.ACTIVE
        if state.progress < 1.0:
            return MECHANICS_WIDGET_CONST.PREPARING
        if state.isDisabled:
            return MECHANICS_WIDGET_CONST.DISABLE
        return MECHANICS_WIDGET_CONST.READY

    def __invalidateState(self, state, isInstantly=False):
        uiState = self.__getDisplayState(state)
        self.__invalidateProgress.reset()
        self.__invalidateProgress(state.isActive, state.progress, state.timeLeft, isInstantly)
        self.as_setStateS(uiState, isInstantly)

    @last_cached_method()
    def __invalidateProgress(self, isActive, progress, timeLeft, isInstantly=False):
        self.as_setProgressS(progress, isInstantly)
        if isActive or progress < 1.0:
            self.as_setTimeS(timeLeft)