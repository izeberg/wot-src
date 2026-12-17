from __future__ import absolute_import
import logging, typing, Event
from battle_achievements_common import getBattleMedalPriority
from script_component.DynamicScriptComponent import DynamicScriptComponent
if typing.TYPE_CHECKING:
    from typing import Any, Dict, List, Tuple
_logger = logging.getLogger(__name__)

class VehicleAchievementsComponent(DynamicScriptComponent):

    def __init__(self, *args, **kwargs):
        super(VehicleAchievementsComponent, self).__init__(*args, **kwargs)
        self.__eventsManager = Event.EventManager()
        self.onMedalsSet = Event.Event(self.__eventsManager)
        self.onMedalReceived = Event.Event(self.__eventsManager)

    @property
    def receivedMedals(self):
        return [ self.__makeMedal(medal) for medal in self.shownMedals ]

    def onDestroy(self):
        self.__eventsManager.clear()
        super(VehicleAchievementsComponent, self).onDestroy()

    def set_shownMedals(self, oldValue):
        if self.__isOwnVehicleReady():
            self.onMedalsSet(self.receivedMedals)

    def setSlice_shownMedals(self, changePath, oldValue):
        if not self.__isOwnVehicleReady():
            return
        startIndex, endIndex = changePath[(-1)]
        for medal in self.shownMedals[startIndex:endIndex]:
            _logger.debug('[BATTLE_ACHIEVEMENTS] Medal received: %s', medal['achievementId'])
            self.onMedalReceived(*self.__makeMedal(medal))

    def _onAvatarReady(self):
        self.set_shownMedals(None)
        return

    def __isOwnVehicleReady(self):
        return self._isAvatarReady and self.entity.isPlayerVehicle

    @staticmethod
    def __makeMedal(medal):
        achievementId = medal['achievementId']
        return (achievementId, medal['medalClass'], getBattleMedalPriority(achievementId))