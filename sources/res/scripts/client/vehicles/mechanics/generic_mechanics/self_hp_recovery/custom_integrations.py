from __future__ import absolute_import
import typing, weakref
from events_handler import eventHandler
from events_containers.common.containers import ContainersListener
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from Vehicle import Vehicle
    from vehicles.mechanics.mechanic_states import IMechanicStatesComponent
    from vehicles.mechanics.generic_mechanics.self_hp_recovery import ISelfHPRecoveryMechanicState

class SelfHPRecoveryEngineIntegration(ContainersListener, IMechanicStatesListenerLogic):

    def __init__(self, vehicle):
        self._vehicle = weakref.proxy(vehicle)
        self.__wasActive = False

    @eventHandler
    def onEventsContainerDestroy(self, events):
        if self.__wasActive:
            self.__toggleVehicleEngine(False)
        self._vehicle = None
        super(SelfHPRecoveryEngineIntegration, self).onEventsContainerDestroy(events)
        return

    @eventHandler
    def onStatePrepared(self, state):
        self.__wasActive = state.isActive
        if state.isActive:
            self.__toggleVehicleEngine(True)

    @eventHandler
    def onStateObservation(self, state):
        if state.isActive == self.__wasActive:
            return
        self.__wasActive = state.isActive
        self.__toggleVehicleEngine(state.isActive)

    def __toggleVehicleEngine(self, isActive):
        appearance = self._vehicle.appearance
        if appearance is None or not appearance.detailedEngineState:
            return
        if isActive:
            appearance.detailedEngineState.pauseEngine()
        else:
            appearance.detailedEngineState.resumeEngine()
        return