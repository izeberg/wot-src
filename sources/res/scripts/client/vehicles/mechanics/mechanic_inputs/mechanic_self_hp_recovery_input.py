from __future__ import absolute_import
from Input import TriggerEvent
from vehicles.mechanics.mechanic_inputs.mechanic_base_input import BaseMechanicInput
from vehicles.mechanics.mechanic_inputs.mechanic_input_profile import MechanicInputProfile
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic

class SelfHPRecoveryInput(BaseMechanicInput, IMechanicStatesListenerLogic):

    def __init__(self, component, activateProfileName, activateActionName, activateCallback, startingCallback, cancelCallback):
        super(SelfHPRecoveryInput, self).__init__()
        self._register(MechanicInputProfile(component.entity, activateProfileName, activateActionName, {TriggerEvent.Triggered: activateCallback, 
           TriggerEvent.Started: startingCallback, 
           TriggerEvent.Canceled: cancelCallback}))