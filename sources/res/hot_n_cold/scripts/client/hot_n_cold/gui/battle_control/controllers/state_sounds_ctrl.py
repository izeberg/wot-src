from __future__ import absolute_import
import typing, BattleReplay, SoundGroups
from constants import ARENA_PERIOD, IS_DEVELOPMENT
from debug_utils import LOG_DEBUG_DEV
from Event import EventsSubscriber
from gui.battle_control.arena_info.interfaces import IArenaPeriodController
from gui.battle_control.controllers.vehicle_passenger import VehiclePassengerInfoWatcher
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from HotNColdBattleStateComponent import HotNColdBattleStateComponent, findBattleStateComponent
from hot_n_cold.gui.battle_watch import isWatchingBattle
from hot_n_cold.gui.hot_n_cold_gui_constants import BATTLE_CTRL_ID
from hot_n_cold_common.hot_n_cold_config import getHotLevelsCount, hotNColdConfigSchema
from hot_n_cold_common.state_sound_cues import pickStateCue
if typing.TYPE_CHECKING:
    from typing import Optional
    from Vehicle import Vehicle

class HotNColdStateSoundsController(IArenaPeriodController, VehiclePassengerInfoWatcher):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(HotNColdStateSoundsController, self).__init__()
        self.__period = ARENA_PERIOD.IDLE
        self.__observedSubscriber = EventsSubscriber()
        self.__level = None
        return

    def getControllerID(self):
        return BATTLE_CTRL_ID.HOT_N_COLD_STATE_SOUNDS_CTRL

    def startControl(self, battleCtx, arenaVisitor):
        self.startVehiclePassengerLateListening(self.__onVehiclePassengerUpdate)

    def stopControl(self):
        self.stopVehiclePassengerListening(self.__onVehiclePassengerUpdate)
        self.__observedSubscriber.unsubscribeFromAllEvents()
        self.__track(None)
        return

    def setPeriodInfo(self, period, endTime, length, additionalInfo):
        self.__period = period

    def invalidatePeriodInfo(self, period, endTime, length, additionalInfo):
        self.__period = period

    def __onVehiclePassengerUpdate(self, vehicle):
        self.__observedSubscriber.unsubscribeFromAllEvents()
        component = None
        if vehicle is not None:
            self.__observedSubscriber.subscribeToEvent(vehicle.events.onDynamicComponentCreated, self.__onDynamicComponentCreated)
            component = findBattleStateComponent(vehicle)
            if component is not None:
                self.__subscribeTo(component)
        self.__track(component)
        return

    def __onDynamicComponentCreated(self, component):
        if isinstance(component, HotNColdBattleStateComponent):
            self.__subscribeTo(component)
            self.__track(component)

    def __subscribeTo(self, component):
        self.__observedSubscriber.subscribeToEvent(component.onStateInfoChanged, self.__onStateInfoChanged)

    def __onStateInfoChanged(self, component):
        vehicle = component.entity
        previousLevel = self.__level
        self.__track(component)
        config = hotNColdConfigSchema.getModel()
        if config is None:
            return
        else:
            cue = pickStateCue(previousLevel, self.__level, getHotLevelsCount(config), hasDeadline=component.stateInfo['endTime'] != 0.0)
            if cue is None or not self.__canPlay(vehicle):
                return
            if IS_DEVELOPMENT:
                LOG_DEBUG_DEV(('[HotNCold] state cue, vehicle={}, level {} -> {}, cue={}').format(vehicle.id, previousLevel, self.__level, cue))
            SoundGroups.g_instance.playSafeSound2D(cue)
            return

    def __track(self, component):
        self.__level = component.stateInfo['level'] if component is not None else None
        return

    def __canPlay(self, vehicle):
        return isWatchingBattle(self.__period, vehicle, self.__sessionProvider.shared.killCamCtrl) and not BattleReplay.g_replayCtrl.isTimeWarpInProgress