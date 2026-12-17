from __future__ import absolute_import
import typing, BigWorld
from account_helpers.settings_core.settings_constants import GRAPHICS
from constants import ARENA_PERIOD, IS_DEVELOPMENT
from debug_utils import LOG_DEBUG_DEV
from Event import EventsSubscriber
from gui.battle_control.arena_info.interfaces import IArenaPeriodController
from gui.battle_control.battle_constants import BATTLE_CTRL_ID, VEHICLE_VIEW_STATE
from gui.battle_control.controllers.battle_hints.component import BattleHintComponent
from gui.battle_control.controllers.battle_hints.queues import BattleHintQueueParams
from gui.battle_control.controllers.hud_state.constants import HUD_STATE
from gui.battle_control.controllers.vehicle_passenger import VehiclePassengerInfoWatcher, hasVehiclePassengerCtrl
from gui.battle_control.view_components import ComponentsBridgeError
from gui.impl.pub.view_component import ViewComponent
from gui.shared import g_eventBus, EVENT_BUS_SCOPE
from gui.shared.events import GameEvent
from helpers import dependency
from helpers.CallbackDelayer import CallbackDelayer
from skeletons.account_helpers.settings_core import ISettingsCore
from skeletons.gui.battle_session import IBattleSessionProvider
from HotNColdBattleStateComponent import HotNColdBattleStateComponent, findBattleStateComponent
from hot_n_cold.gui.impl.gen.view_models.views.battle.hot_n_cold_state_model import HotNColdStateModel
from hot_n_cold_common.battle_widget_timing import toWidgetTiming
from hot_n_cold_constants import COLD_LEVEL, HEAT_LOCK_ALLY_TEAM_HINT
if typing.TYPE_CHECKING:
    from typing import Any, Dict, Optional
    from hints.battle.schemas.base import CHMType
    from Vehicle import Vehicle
_BATTLE_START_PLAQUE_DURATION = 2.0
_NO_LIFESTEAL = {'percentage': 0, 'isBoosted': False}
_FULL_STATS_EVENTS = (
 GameEvent.FULL_STATS, GameEvent.FULL_STATS_QUEST_PROGRESS)
HEAT_LOCK_RIBBON_ALIAS = 'hotNColdHeatLockRibbon'
HEAT_LOCK_RIBBON_QUEUE = BattleHintQueueParams(name='hot_n_cold_heat_lock', withFadeOut=True)

class HotNColdStatePresenter(BattleHintComponent, ViewComponent, IArenaPeriodController, VehiclePassengerInfoWatcher):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    __settingsCore = dependency.descriptor(ISettingsCore)

    def __init__(self):
        super(HotNColdStatePresenter, self).__init__(battleHintsQueueParams=HEAT_LOCK_RIBBON_QUEUE, model=HotNColdStateModel, enabled=False)
        self.__observedVehicleID = None
        self.__observedSubscriber = EventsSubscriber()
        self.__delayer = CallbackDelayer()
        self.__isBattleLoading = True
        self.__period = ARENA_PERIOD.IDLE
        self.__battleStartTime = 0
        self.__isSwitchingVehicle = False
        self.__isFullStatsShown = False
        return

    @property
    def viewModel(self):
        return super(HotNColdStatePresenter, self).getViewModel()

    def getControllerID(self):
        return BATTLE_CTRL_ID.GUI

    def getAlias(self):
        return HEAT_LOCK_RIBBON_ALIAS

    def prepare(self):
        super(HotNColdStatePresenter, self).prepare()
        g_eventBus.addListener(GameEvent.BATTLE_LOADING, self.__onBattleLoading, EVENT_BUS_SCOPE.BATTLE)
        for eventType in _FULL_STATS_EVENTS:
            g_eventBus.addListener(eventType, self.__onFullStats, EVENT_BUS_SCOPE.BATTLE)

        vehicleState = self.__sessionProvider.shared.vehicleState
        if vehicleState is not None:
            vehicleState.onVehicleStateUpdated += self.__onVehicleStateUpdated
        self.startVehiclePassengerLateListening(self.__onVehiclePassengerUpdate)
        self.__sessionProvider.addArenaCtrl(self)
        self.__settingsCore.onSettingsChanged += self.__onSettingsChanged
        self.__sessionProvider.onBattleSessionStart += self.__onBattleSessionStart
        hudState = self.__sessionProvider.shared.hudStateCtrl
        if hudState is not None:
            hudState.onStateChanged += self.__onHudStateChanged
        self.__registerHintComponent()
        return

    def setPeriodInfo(self, period, endTime, length, additionalInfo):
        self.__onPeriodChanged(period, endTime, length)

    def invalidatePeriodInfo(self, period, endTime, length, additionalInfo):
        self.__onPeriodChanged(period, endTime, length)

    def _onLoading(self, *args, **kwargs):
        super(HotNColdStatePresenter, self)._onLoading(*args, **kwargs)
        self.viewModel.setIsColorBlind(self.__settingsCore.getSetting(GRAPHICS.COLOR_BLIND))
        self.__publishObservedState()

    def _finalize(self):
        self.__sessionProvider.removeViewComponent(HEAT_LOCK_RIBBON_ALIAS)
        self.__sessionProvider.onBattleSessionStart -= self.__onBattleSessionStart
        self.__settingsCore.onSettingsChanged -= self.__onSettingsChanged
        self.__sessionProvider.removeArenaCtrl(self)
        self.stopVehiclePassengerListening(self.__onVehiclePassengerUpdate)
        self.__observedSubscriber.unsubscribeFromAllEvents()
        hudState = self.__sessionProvider.shared.hudStateCtrl
        if hudState is not None:
            hudState.onStateChanged -= self.__onHudStateChanged
        vehicleState = self.__sessionProvider.shared.vehicleState
        if vehicleState is not None:
            vehicleState.onVehicleStateUpdated -= self.__onVehicleStateUpdated
        for eventType in _FULL_STATS_EVENTS:
            g_eventBus.removeListener(eventType, self.__onFullStats, EVENT_BUS_SCOPE.BATTLE)

        g_eventBus.removeListener(GameEvent.BATTLE_LOADING, self.__onBattleLoading, EVENT_BUS_SCOPE.BATTLE)
        self.__delayer.destroy()
        super(HotNColdStatePresenter, self)._finalize()
        return

    def _showHint(self, model, params):
        isAlly = model.uniqueName == HEAT_LOCK_ALLY_TEAM_HINT
        with self.viewModel.transaction() as (viewModel):
            viewModel.setIsHeatLockRibbonAlly(isAlly)
            viewModel.setIsHeatLockRibbonShown(True)

    def _hideHint(self):
        self.viewModel.setIsHeatLockRibbonShown(False)

    def _getEvents(self):
        return super(HotNColdStatePresenter, self)._getEvents() + (
         (
          self.viewModel.onHeatLockRibbonFadedOut, self.__onRibbonFadedOut),)

    def __onRibbonFadedOut(self, *_):
        self.onFadeOutFinished()

    def __onBattleSessionStart(self):
        self.__registerHintComponent()

    def __registerHintComponent(self):
        try:
            self.__sessionProvider.registerViewComponents((BATTLE_CTRL_ID.BATTLE_HINTS, (HEAT_LOCK_RIBBON_ALIAS,)))
        except ComponentsBridgeError:
            pass

        self.__sessionProvider.addViewComponent(HEAT_LOCK_RIBBON_ALIAS, self)

    def __onHudStateChanged(self, diff):
        if HUD_STATE.IS_GUI_VISIBLE in diff:
            self.__updateVisibility()

    def __isGuiVisible(self):
        hudState = self.__sessionProvider.shared.hudStateCtrl
        return hudState is None or hudState.get(HUD_STATE.IS_GUI_VISIBLE) is not False

    def __onBattleLoading(self, event):
        self.__isBattleLoading = event.ctx['isShown']
        self.__updateVisibility()

    def __onFullStats(self, event):
        self.__isFullStatsShown = event.ctx['isDown']
        self.__updateVisibility()

    def __onSettingsChanged(self, diff):
        if GRAPHICS.COLOR_BLIND in diff:
            self.viewModel.setIsColorBlind(diff[GRAPHICS.COLOR_BLIND])

    def __onPeriodChanged(self, period, endTime, length):
        self.__period = period
        self.__battleStartTime = endTime - length
        self.__updateVisibility()

    def __onVehiclePassengerUpdate(self, vehicle):
        self.__observedSubscriber.unsubscribeFromAllEvents()
        self.__observedVehicleID = vehicle.id if vehicle is not None else None
        if vehicle is not None:
            self.__observedSubscriber.subscribeToEvent(vehicle.events.onDynamicComponentCreated, self.__onDynamicComponentCreated)
            battleState = findBattleStateComponent(vehicle)
            if battleState is not None:
                self.__subscribeToBattleState(battleState)
        self.__isSwitchingVehicle = False
        self.__publishObservedState()
        self.__updateVisibility()
        return

    def __onDynamicComponentCreated(self, component):
        if isinstance(component, HotNColdBattleStateComponent):
            self.__subscribeToBattleState(component)
            self.__publishStateInfo(component.stateInfo, component.lifestealInfo)

    def __subscribeToBattleState(self, battleState):
        self.__observedSubscriber.subscribeToEvent(battleState.onStateInfoChanged, self.__onStateInfoChanged)
        self.__observedSubscriber.subscribeToEvent(battleState.onLifestealInfoChanged, self.__onLifestealInfoChanged)

    def __onVehicleStateUpdated(self, stateID, _):
        if stateID == VEHICLE_VIEW_STATE.SWITCHING:
            self.__isSwitchingVehicle = True
            self.__updateVisibility()

    def __onStateInfoChanged(self, battleState):
        self.__publishStateInfo(battleState.stateInfo, isStateChange=True)

    def __onLifestealInfoChanged(self, battleState):
        self._publishLifesteal(battleState.lifestealInfo)

    @hasVehiclePassengerCtrl(defReturn=False)
    def __isCurrentVehicleAlive(self, passengerCtrl=None):
        return passengerCtrl.isCurrentVehicleAlive

    def __updateVisibility(self):
        isBattle = self.__period == ARENA_PERIOD.BATTLE
        plaqueLeft = self.__battleStartTime + _BATTLE_START_PLAQUE_DURATION - BigWorld.serverTime()
        if isBattle and plaqueLeft > 0:
            self.__delayer.delayCallback(plaqueLeft, self.__updateVisibility)
        isBattleOnScreen = isBattle and plaqueLeft <= 0 and not self.__isBattleLoading and not self.__isFullStatsShown and self.__isGuiVisible()
        isOnAliveVehicle = not self.__isSwitchingVehicle and self.__isCurrentVehicleAlive()
        self.setEnabled(isBattleOnScreen and isOnAliveVehicle)

    def __publishObservedState(self):
        vehicle = BigWorld.entities.get(self.__observedVehicleID) if self.__observedVehicleID is not None else None
        battleState = findBattleStateComponent(vehicle) if vehicle is not None else None
        if battleState is None:
            self._publish(COLD_LEVEL, 0, 0, _NO_LIFESTEAL)
            return
        else:
            self.__publishStateInfo(battleState.stateInfo, battleState.lifestealInfo)
            return

    def __publishStateInfo(self, stateInfo, lifestealInfo=None, isStateChange=False):
        level, startTimeMs, durationMs = toWidgetTiming(stateInfo, BigWorld.serverTime(), BigWorld.time())
        if IS_DEVELOPMENT:
            LOG_DEBUG_DEV(('[HotNCold] battle widget, vehicle={}, stateInfo={}, startTime={}, duration={}, stateChange={}').format(self.__observedVehicleID, stateInfo, startTimeMs, durationMs, isStateChange))
        self._publish(level, startTimeMs, durationMs, lifestealInfo, isStateChange)

    def _publish(self, level, startTimeMs, durationMs, lifestealInfo=None, isStateChange=False):
        with self.viewModel.transaction() as (model):
            model.setLevel(level)
            model.setStartTime(startTimeMs)
            model.setDuration(durationMs)
            model.setIsStateChange(isStateChange)
            if lifestealInfo is not None:
                self.__writeLifesteal(model, lifestealInfo)
        return

    def _publishLifesteal(self, lifestealInfo):
        with self.viewModel.transaction() as (model):
            self.__writeLifesteal(model, lifestealInfo)

    @staticmethod
    def __writeLifesteal(model, lifestealInfo):
        model.setLifestealPercentage(lifestealInfo['percentage'])
        model.setIsLifestealBoosted(lifestealInfo['isBoosted'])