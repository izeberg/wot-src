from __future__ import absolute_import
from gui.prb_control.entities.base.actions_validator import ActionsValidatorComposite
from gui.prb_control.entities.base.legacy.actions_validator import LegacyVehicleValid

class TrainingActionsValidator(ActionsValidatorComposite):

    def __init__(self, entity):
        super(TrainingActionsValidator, self).__init__(entity)
        self.addValidator(LegacyVehicleValid(entity))