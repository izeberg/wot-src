from __future__ import absolute_import
import typing
from GenericComponents import COMPOSITION_ROOT_SLOT_NAME
from cache import last_cached_method
from cgf_events import gun_events
from constants import UNKNOWN_VEHICLE_ID
from events_handler import eventHandler
from gui.battle_control.controllers.vehicle_passenger import hasVehiclePassengerCtrl, VehiclePassengerInfoWatcher
from vehicle_systems.components.vehicle_variable_storage import VehicleCompositionRootVars
from vehicles.components.component_events import VehicleComponentEventsCoreIntegration
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic, MechanicStatesEvents
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.vehicle_passenger import IVehiclePassengerController
    from MenacingGazeController import MenacingGazeState

class MenacingGazeStatesEvents(MechanicStatesEvents):

    def _createCoreIntegration(self):
        return MenacingGazeMarkCoreIntegration(self, self._getComponent())


class MenacingGazeMarkCoreIntegration(VehicleComponentEventsCoreIntegration, IMechanicStatesListenerLogic, VehiclePassengerInfoWatcher):

    def __init__(self, events, component):
        self.__markedTargetID = UNKNOWN_VEHICLE_ID
        self.__isVisibleForPassenger = self.__getVisibleByPassenger(component.entity.id)
        super(MenacingGazeMarkCoreIntegration, self).__init__(events, component)
        self.startVehiclePassengerLateListening(self.__onVehiclePassengerUpdate)

    @eventHandler
    def onStatePrepared(self, state):
        self.__markedTargetID = state.mark.targetID
        self.__post(self.__markedTargetID, self.__isVisibleForPassenger, False)

    @eventHandler
    def onStateObservation(self, state):
        targetID = state.mark.targetID
        if targetID == self.__markedTargetID:
            return
        self.__post(self.__markedTargetID, False, False)
        self.__markedTargetID = targetID
        visible = self.__isVisibleForPassenger
        self.__post(targetID, visible, visible)

    @eventHandler
    def onEventsContainerDestroy(self, events):
        self.stopVehiclePassengerListening(self.__onVehiclePassengerUpdate)
        self.__post(self.__markedTargetID, False, False)
        super(MenacingGazeMarkCoreIntegration, self).onEventsContainerDestroy(events)

    def __onVehiclePassengerUpdate(self, *_, **__):
        visible = self.__getVisibleByPassenger(self._vehicleID)
        if visible == self.__isVisibleForPassenger:
            return
        self.__isVisibleForPassenger = visible
        self.__post(self.__markedTargetID, visible, False)

    @hasVehiclePassengerCtrl(defReturn=False)
    def __getVisibleByPassenger(self, vehicleID, passengerCtrl=None):
        return vehicleID == passengerCtrl.currentVehicleID and passengerCtrl.isCurrentVehicleAlive and passengerCtrl.isCurrentVehicleFPV

    @last_cached_method()
    def __post(self, targetID, marked, blink):
        if targetID == UNKNOWN_VEHICLE_ID:
            return
        gun_events.postVehicularVariablesChangedEvent(self._spaceID, targetID, COMPOSITION_ROOT_SLOT_NAME, {VehicleCompositionRootVars.CUSTOM_HIGHLIGHT.value: bool(marked), 
           VehicleCompositionRootVars.MENACING_GAZE_MARK_BLINK.value: bool(blink)})