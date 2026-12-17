from __future__ import absolute_import
import typing
from collections import namedtuple
import BigWorld, CommandMapping
from cache import last_cached_method
from constants import PHASED_MECHANIC_STATE
from events_containers.common.containers import IClientEventsContainerListener
from events_handler import eventHandler, subscribeToEvents, unsubscribeFromEvents
from frameworks.wulf import Array
from gui.battle_control.controllers.vehicle_passenger import VehiclePassengerInfoWatcher, hasVehiclePassengerCtrl
from gui.impl.gen.view_models.views.battle.shared.hot_key_model import HotKeyModel
from gui.impl.gen.view_models.views.battle.shared.ability_widget_state import State
from gui.impl.gen.view_models.views.battle.vehicle_mechanics.menacing_gaze.menacing_gaze_ability_model import MenacingGazeAbilityModel
from gui.impl.pub.view_component import ViewComponent
from gui.shared.utils.key_mapping import getReadableKey
from gui.veh_mechanics.battle.updaters.hotkey_updaters import HotKeysViewUpdater, IHotKeysView
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_commands_updater import VehicleMechanicCommandsUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdatersCollection
from helpers import dependency
from helpers.time_utils import secondsToMS
from items.vehicle_mechanics_types import VehicleMechanicKeys
from skeletons.gui.battle_session import IBattleSessionProvider
from vehicles.mechanics.mechanic_commands import IMechanicCommandsListenerLogic
from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from gui.veh_mechanics.battle.updaters.hotkey_updaters import HotKeyCommand
    from MenacingGazeController import MenacingGazeState
HotKeyData = namedtuple('HotKeyData', ['command', 'isLong'])

class MenacingGazeAbilityPresenter(ViewComponent, IClientEventsContainerListener, VehiclePassengerInfoWatcher, IHotKeysView, IMechanicCommandsListenerLogic, IMechanicStatesListenerLogic):
    _VEHICLE_MECHANIC = VehicleMechanicKeys.MENACING_GAZE
    _HOT_KEY_MAP = {CommandMapping.CMD_CM_SPECIAL_ABILITY: (
                                             HotKeyData(VehicleMechanicCommand.ACTIVATE.value, False),)}
    _UI_STATES = {PHASED_MECHANIC_STATE.NOT_RUNNING: State.PRE_BATTLE, 
       PHASED_MECHANIC_STATE.DEPLOYING: State.DEPLOYING, 
       PHASED_MECHANIC_STATE.PREPARING: State.COOLDOWN, 
       PHASED_MECHANIC_STATE.READY: State.READY, 
       PHASED_MECHANIC_STATE.DISABLED: State.DISABLED}
    _DEFAULT_UI_STATE = State.DISABLED
    _TIMED_STATES = (State.COOLDOWN, State.DEPLOYING)
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(MenacingGazeAbilityPresenter, self).__init__(model=MenacingGazeAbilityModel)
        self.__updaters = ViewUpdatersCollection()
        self.__isPlayerVehicle = False
        self.__state = None
        return

    @property
    def viewModel(self):
        return super(MenacingGazeAbilityPresenter, self).getViewModel()

    @eventHandler
    def onEventsContainerDestroy(self, events):
        unsubscribeFromEvents(self, events)

    @eventHandler
    def onMechanicCommand(self, command):
        with self.viewModel as (model):
            for hotKeyModel in model.getHotKeys():
                if hotKeyModel.getCommand() == command.value:
                    hotKeyModel.setPressTime(int(BigWorld.time() * 1000))

    @eventHandler
    def onStatePrepared(self, state):
        self.__processState(state)

    @eventHandler
    def onStateTransition(self, prevState, newState):
        self.__processState(newState)

    def subscribeTo(self, events, raiseException=False):
        subscribeToEvents(self, events, raiseException=raiseException)

    def unsubscribeFrom(self, events):
        unsubscribeFromEvents(self, events)

    def lateSubscribeTo(self, events):
        if events is not None:
            events.lateSubscribe(self)
        return

    def setHotkeys(self, hotKeyCommands):
        hotKeysArray = Array()
        for hotKeyCommand in hotKeyCommands:
            keyName = getReadableKey(hotKeyCommand.command) if hotKeyCommand.key else ''
            for data in self._HOT_KEY_MAP.get(hotKeyCommand.command, ()):
                hotKeyModel = HotKeyModel()
                hotKeyModel.setCommand(data.command)
                hotKeyModel.setKeyName(keyName)
                hotKeyModel.setIsLong(data.isLong)
                hotKeysArray.addViewModel(hotKeyModel)

        with self.viewModel as (model):
            model.setHotKeys(hotKeysArray)

    def _initialize(self, *args, **kwargs):
        super(MenacingGazeAbilityPresenter, self)._initialize(*args, **kwargs)
        self.startVehiclePassengerLateListening(self.__onVehicleControlling)
        self.__updaters.initialize([
         VehicleMechanicStatesUpdater(self._VEHICLE_MECHANIC, self),
         VehicleMechanicCommandsUpdater(self._VEHICLE_MECHANIC, self),
         HotKeysViewUpdater(list(self._HOT_KEY_MAP), self)])

    def _finalize(self):
        self.stopVehiclePassengerListening(self.__onVehicleControlling)
        self.__updaters.finalize()
        self.__updaters.destroy()
        self.__state = None
        super(MenacingGazeAbilityPresenter, self)._finalize()
        return

    @hasVehiclePassengerCtrl()
    def __onVehicleControlling(self, _, passengerCtrl=None):
        isPlayerVehicle = passengerCtrl.isCurrentPlayerVehicle
        hotKeyVisible = not self.__sessionProvider.isReplayPlaying and isPlayerVehicle
        with self.viewModel as (model):
            model.setHotKeyVisible(hotKeyVisible)
        if isPlayerVehicle == self.__isPlayerVehicle:
            return
        else:
            self.__isPlayerVehicle = isPlayerVehicle
            if self.__state is not None:
                self.__processState(self.__state)
            return

    def __processState(self, state):
        self.__state = state
        uiState = self._UI_STATES.get(state.state, self._DEFAULT_UI_STATE)
        if uiState == State.READY and not self.__isReady(state):
            uiState = State.NOT_READY
        rawTimes = (state.baseTime, state.endTime) if uiState in self._TIMED_STATES else None
        with self.viewModel as (model):
            self.__writeAbilityState(model, uiState)
            self.__writeAbilityTimes(model, rawTimes)
        return

    def __isReady(self, state):
        return state.isReady and self.__isPlayerVehicle and not self.__sessionProvider.isReplayPlaying

    @last_cached_method(key=lambda model, uiState: uiState)
    def __writeAbilityState(self, model, uiState):
        model.setState(uiState)

    @last_cached_method(key=lambda model, rawTimes: rawTimes)
    def __writeAbilityTimes(self, model, rawTimes):
        timer = model.cooldownTimer
        if rawTimes is None:
            timer.setDuration(0.0)
        else:
            duration, endTime = rawTimes
            elapsed = max(0.0, duration - (endTime - BigWorld.serverTime()))
            timer.setDuration(secondsToMS(duration))
            timer.setElapsed(secondsToMS(elapsed))
            timer.setStartTimestamp(int(secondsToMS(BigWorld.time() - elapsed)))
        return