from __future__ import absolute_import
import typing, CommandMapping, SelfHPRecoveryController
from cache import last_cached_method
from constants import PHASED_MECHANIC_STATE, SELF_HP_RECOVERY_INTERRUPT_REASON
from events_containers.common.containers import ContainersListener
from events_handler import eventHandler
from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import HotKeyData
from gui.Scaleform.daapi.view.meta.HpRecoveryWidgetMeta import HpRecoveryWidgetMeta
from gui.Scaleform.genConsts.HP_RECOVERY_WIDGET_CONSTS import HP_RECOVERY_WIDGET_CONSTS
from gui.veh_mechanics.battle.updaters.hotkey_updaters import HotKeysViewUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_commands_updater import VehicleMechanicCommandsUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater import VehicleMechanicPassengerUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.mechanics.mechanic_commands import IMechanicCommandsListenerLogic
from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from vehicles.mechanics.generic_mechanics.self_hp_recovery import ISelfHPRecoveryMechanicState
    from gui.veh_mechanics.battle.updaters.updaters_common import IViewUpdater

class SelfHpRecoveryMechanicWidget(HpRecoveryWidgetMeta, ContainersListener, IMechanicStatesListenerLogic, IMechanicCommandsListenerLogic):
    _HP_RECOVERY_UI_STATES = {(PHASED_MECHANIC_STATE.DEPLOYING, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.COOLDOWN, 
       (PHASED_MECHANIC_STATE.READY, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.READY, 
       (PHASED_MECHANIC_STATE.ACTIVE, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.ACTIVE, 
       (PHASED_MECHANIC_STATE.DISABLED, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.DISABLED, 
       (PHASED_MECHANIC_STATE.UNAVAILABLE, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.READY, 
       (PHASED_MECHANIC_STATE.PREPARING, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.COOLDOWN, 
       (PHASED_MECHANIC_STATE.PREPARING, SELF_HP_RECOVERY_INTERRUPT_REASON.NATURAL): HP_RECOVERY_WIDGET_CONSTS.COOLDOWN_SUCCESS, 
       (PHASED_MECHANIC_STATE.PREPARING, SELF_HP_RECOVERY_INTERRUPT_REASON.MANUAL): HP_RECOVERY_WIDGET_CONSTS.COOLDOWN_CANCELLED, 
       (PHASED_MECHANIC_STATE.PREPARING, SELF_HP_RECOVERY_INTERRUPT_REASON.DAMAGE): HP_RECOVERY_WIDGET_CONSTS.COOLDOWN_INTERRUPTED, 
       (PHASED_MECHANIC_STATE.PREPARING, SELF_HP_RECOVERY_INTERRUPT_REASON.OTHER): HP_RECOVERY_WIDGET_CONSTS.COOLDOWN_INTERRUPTED, 
       (PHASED_MECHANIC_STATE.EMPTY, SELF_HP_RECOVERY_INTERRUPT_REASON.NATURAL): HP_RECOVERY_WIDGET_CONSTS.IDLE_SUCCESS, 
       (PHASED_MECHANIC_STATE.EMPTY, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE): HP_RECOVERY_WIDGET_CONSTS.IDLE_SUCCESS, 
       (PHASED_MECHANIC_STATE.EMPTY, SELF_HP_RECOVERY_INTERRUPT_REASON.MANUAL): HP_RECOVERY_WIDGET_CONSTS.IDLE_CANCELLED, 
       (PHASED_MECHANIC_STATE.EMPTY, SELF_HP_RECOVERY_INTERRUPT_REASON.DAMAGE): HP_RECOVERY_WIDGET_CONSTS.IDLE_INTERRUPTED, 
       (PHASED_MECHANIC_STATE.EMPTY, SELF_HP_RECOVERY_INTERRUPT_REASON.OTHER): HP_RECOVERY_WIDGET_CONSTS.IDLE_INTERRUPTED}
    _HOT_KEY_MAP = {CommandMapping.CMD_CM_SPECIAL_ABILITY: [
                                             HotKeyData(VehicleMechanicCommand.ALTERNATIVE_ACTIVATE.value, True)]}

    @eventHandler
    def onStatePrepared(self, state):
        self.__invalidateAll(state, isInstantly=True)

    @eventHandler
    def onStateObservation(self, state):
        self.__invalidateAll(state)

    @eventHandler
    def onStateTick(self, state):
        self.__invalidateProgress(state.progress, state.timeLeft)

    @eventHandler
    def onMechanicCommand(self, command):
        self.as_setCommandS(command.value, VehicleMechanicCommand.ALTERNATIVE_ACTIVATE.value, SelfHPRecoveryController.ALT_ACTIVATION_HOLD_DURATION)

    def _getViewUpdaters(self):
        return [
         VehicleMechanicPassengerUpdater(VehicleMechanicKeys.SELF_HP_RECOVERY, self),
         VehicleMechanicCommandsUpdater(VehicleMechanicKeys.SELF_HP_RECOVERY, self),
         VehicleMechanicStatesUpdater(VehicleMechanicKeys.SELF_HP_RECOVERY, self),
         HotKeysViewUpdater(list(self._HOT_KEY_MAP), self)]

    def __getDisplayState(self, state):
        if state.state == PHASED_MECHANIC_STATE.NOT_RUNNING:
            if state.timeLeft > 0:
                return HP_RECOVERY_WIDGET_CONSTS.DEPLOY
            return HP_RECOVERY_WIDGET_CONSTS.READY
        return self._HP_RECOVERY_UI_STATES.get((
         state.state, state.interruptReason), self._HP_RECOVERY_UI_STATES[(
         state.state, SELF_HP_RECOVERY_INTERRUPT_REASON.NONE)])

    def __invalidateAll(self, state, isInstantly=False):
        self.as_setStateS(self.__getDisplayState(state), isInstantly)
        self.__invalidateProgress.reset()
        self.__invalidateProgress(state.progress, state.timeLeft)
        self.as_setUseCountS(state.usesLeft)
        self.as_setHotKeyStateS(state.isAvailable or state.isActive)

    @last_cached_method()
    def __invalidateProgress(self, progress, timeLeft):
        self.as_setProgressS(progress)
        self.as_setTimeS(timeLeft)