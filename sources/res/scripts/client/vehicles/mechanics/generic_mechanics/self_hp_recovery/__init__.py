from __future__ import absolute_import
from constants import PHASED_MECHANIC_STATE, SELF_HP_RECOVERY_INTERRUPT_REASON
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.generic_mechanics.self_hp_recovery.custom_integrations import SelfHPRecoveryEngineIntegration
from vehicles.mechanics.generic_mechanics.self_hp_recovery.mechanic_interfaces import ISelfHPRecoveryMechanicState
from vehicles.mechanics.generic_mechanics.self_hp_recovery.mechanic_models import SelfHPRecoveryMechanicState, SelfHPRecoveryAmmoState
from vehicles.mechanics.mechanic_states import createMechanicStatesEvents
__all__ = ('ISelfHPRecoveryMechanicState', 'SelfHPRecoveryMechanicState', 'SelfHPRecoveryAmmoState',
           'DEFAULT_SELF_HP_RECOVERY_MECHANIC_STATE', 'createSelfHPRecoveryStatesEvents')
DEFAULT_SELF_HP_RECOVERY_MECHANIC_STATE = SelfHPRecoveryMechanicState(PHASED_MECHANIC_STATE.NOT_RUNNING, usageCount=0, baseTime=0.0, endTime=0.0, interruptReason=SELF_HP_RECOVERY_INTERRUPT_REASON.NONE)

@activateEventsContainer()
def createSelfHPRecoveryStatesEvents(vehicle, component, **_):
    statesEvents = createMechanicStatesEvents(component)
    SelfHPRecoveryEngineIntegration(vehicle).subscribeTo(statesEvents)
    return statesEvents