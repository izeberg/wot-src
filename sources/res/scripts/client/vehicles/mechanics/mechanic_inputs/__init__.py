from __future__ import absolute_import
from typing import TYPE_CHECKING
from vehicles.mechanics.mechanic_inputs.mechanic_arl_input import AuxiliaryRocketLauncherInput
from vehicles.mechanics.mechanic_inputs.mechanic_self_hp_recovery_input import SelfHPRecoveryInput
from vehicles.mechanics.mechanic_inputs.mechanic_single_input import MechanicSingleInput
if TYPE_CHECKING:
    from typing import Any, Optional, Callable
__all__ = ('createMechanicSingleInput', 'createAuxiliaryRocketLauncherInput', 'createSelfHPRecoveryInput')

def createMechanicSingleInput(component, profileName, actionName, inputCallback):
    mechanicSingleInput = MechanicSingleInput(component, profileName, actionName, inputCallback)
    component.lifeCycleEvents.lateSubscribe(mechanicSingleInput)
    return mechanicSingleInput


def createAuxiliaryRocketLauncherInput(component, switchModeProfileName, switchModeActionName, activateProfileName, activateActionName, switchModeCallback, activateCallback):
    auxiliaryRocketLauncherInput = AuxiliaryRocketLauncherInput(component, switchModeProfileName, switchModeActionName, activateProfileName, activateActionName, switchModeCallback, activateCallback)
    component.lifeCycleEvents.lateSubscribe(auxiliaryRocketLauncherInput)
    component.statesEvents.lateSubscribe(auxiliaryRocketLauncherInput)
    return auxiliaryRocketLauncherInput


def createSelfHPRecoveryInput(component, activateProfileName, activateActionName, activateCallback, startingCallback, cancelCallback):
    selfHPRecoveryInput = SelfHPRecoveryInput(component, activateProfileName, activateActionName, activateCallback, startingCallback, cancelCallback)
    component.lifeCycleEvents.lateSubscribe(selfHPRecoveryInput)
    return selfHPRecoveryInput