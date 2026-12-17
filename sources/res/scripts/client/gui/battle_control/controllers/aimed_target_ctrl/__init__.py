from __future__ import absolute_import
import typing
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_ctrl import AimedTargetController
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_integration import CurrentVehicleAimedTargetNotifier
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_interfaces import IAimedTargetController, IAimedTargetListener
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_models import AimedTargetInfo, UNKNOWN_AIMED_TARGET
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.feedback_adaptor import BattleFeedbackAdaptor
    from gui.battle_control.controllers.vehicles_tracking import IVehiclesTrackingController
__all__ = ('AimedTargetController', 'AimedTargetInfo', 'IAimedTargetController', 'IAimedTargetListener',
           'UNKNOWN_AIMED_TARGET', 'createAimedTargetController')

def createAimedTargetController(feedback, vehiclesTrackingCtrl):
    controller = AimedTargetController(feedback)
    CurrentVehicleAimedTargetNotifier(vehiclesTrackingCtrl.vehicleTrackers).subscribeTo(controller)
    return controller