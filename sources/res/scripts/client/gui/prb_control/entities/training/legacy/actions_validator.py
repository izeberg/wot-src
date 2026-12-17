from gui.prb_control.entities.base.actions_validator import ActionsValidatorComposite, CurrentVehicleActionsValidator
from gui.prb_control.entities.base.legacy.actions_validator import LegacyVehicleValid

class TrainingIntroActionsValidator(ActionsValidatorComposite):

    def __init__(self, entity):
        validators = [
         CurrentVehicleActionsValidator(entity)]
        super(TrainingIntroActionsValidator, self).__init__(entity, validators)


class TrainingActionsValidator(TrainingIntroActionsValidator):

    def __init__(self, entity):
        super(TrainingActionsValidator, self).__init__(entity)
        self.addValidator(LegacyVehicleValid(entity))