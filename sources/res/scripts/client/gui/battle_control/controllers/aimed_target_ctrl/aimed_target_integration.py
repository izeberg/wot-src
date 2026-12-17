from __future__ import absolute_import
import typing, weakref
from events_containers.common.containers import ContainersListener
from events_handler import eventHandler
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_interfaces import IAimedTargetListener
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_models import UNKNOWN_AIMED_TARGET
from vehicles.entities.vehicle_trackers import IVehicleEntityTrackerListenerLogic
if typing.TYPE_CHECKING:
    from Vehicle import Vehicle
    from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_models import AimedTargetInfo
    from gui.battle_control.controllers.vehicles_tracking.tracking_interfaces import IVehicleTrackers

class CurrentVehicleAimedTargetNotifier(ContainersListener, IVehicleEntityTrackerListenerLogic, IAimedTargetListener):

    def __init__(self, vehicleTrackers):
        super(CurrentVehicleAimedTargetNotifier, self).__init__()
        self.__trackers = vehicleTrackers
        self.__aimedTarget = UNKNOWN_AIMED_TARGET
        self.__vehicleRef = None
        return

    @eventHandler
    def onStartControl(self):
        self.__trackers.startCurrentVehicleTracking(self)

    @eventHandler
    def onStopControl(self):
        self.__trackers.stopCurrentVehicleTracking(self)

    @eventHandler
    def onAimedTargetUpdated(self, aimedTargetInfo):
        self.__aimedTarget = aimedTargetInfo
        self.__notify(self.__getTrackedVehicle(), aimedTargetInfo)

    @eventHandler
    def onVehicleEntityCatching(self, vehicle):
        self.__vehicleRef = weakref.ref(vehicle)
        self.__notify(vehicle, self.__aimedTarget)

    @eventHandler
    def onVehicleEntityReleasing(self, vehicle):
        self.__vehicleRef = None
        self.__notify(vehicle, UNKNOWN_AIMED_TARGET)
        return

    def __getTrackedVehicle(self):
        if self.__vehicleRef is not None:
            return self.__vehicleRef()
        else:
            return

    @staticmethod
    def __notify(vehicle, aimedTargetInfo):
        events = vehicle.events if vehicle is not None else None
        if events is not None:
            events.updatePlayerAimedTarget(aimedTargetInfo.cameraTargetID, aimedTargetInfo.markerTargetID)
        return