from __future__ import absolute_import
import typing, weakref, BigWorld
from events_containers.common.containers import ClientEventsContainer, ClientEventsContainerDebugger
from vehicles.entities import AimedTargetSource
from vehicles.entities.vehicle_events.interfaces import IVehicleEventsLogic
if typing.TYPE_CHECKING:
    from gui.battle_control.components_states.ammo import IComponentAmmoState
    from vehicles.entities.vehicle_events.interfaces import IVehicleEventsListener
    from Vehicle import Vehicle

class VehicleEvents(ClientEventsContainer, IVehicleEventsLogic):

    def __init__(self, vehicle):
        super(VehicleEvents, self).__init__()
        self.__vehicle = weakref.proxy(vehicle)
        self.onAppearanceReady = self._createEvent()
        self.onAppearanceComponentsReady = self._createEvent()
        self.onAppearanceReset = self._createEvent()
        self.onSiegeStateUpdated = self._createEvent()
        self.onVehicleDestroyed = self._createEvent()
        self.onCollectAmmoStates = self._createEvent()
        self.onCollectShotParams = self._createEvent()
        self.onCurrentShellChanged = self._createEvent()
        self.onDynamicComponentCreated = self._createEvent()
        self.onDynamicComponentDestroyed = self._createEvent()
        self.onObserverVehicleDataUpdated = self._createEvent()
        self.onPlayerTargetFocus = self._createLateEvent(self.__latePlayerTargetFocus)
        self.onPlayerTargetBlur = self._createEvent()
        self.onDiscreteShotDone = self._createEvent()
        self.onShowDamageFromShot = self._createEvent()
        self.onVehicleHealthChanged = self._createEvent()
        self.onUpdateVehicleEffects = self._createEvent()
        self.__playerTargetIDs = {}

    def destroy(self):
        self.__vehicle = None
        self.__playerTargetIDs.clear()
        self.onVehicleDestroyed()
        super(VehicleEvents, self).destroy()
        return

    def lateSubscribe(self, listener):
        self.__latePlayerTargetFocus(listener.onPlayerTargetFocus)
        super(VehicleEvents, self).lateSubscribe(listener)

    def collectAmmoStates(self):
        ammoStates = {}
        self.onCollectAmmoStates(ammoStates)
        return ammoStates

    def updatePlayerAimedTarget(self, cameraTargetID, markerTargetID):
        self.__switchPlayerTarget(AimedTargetSource.CAMERA, cameraTargetID)
        self.__switchPlayerTarget(AimedTargetSource.MARKER, markerTargetID)

    def _createEventsDebugger(self):
        return VehicleEventsDebugger(self, self.__vehicle.id)

    def __getPlayerAimedTarget(self, source):
        targetID = self.__playerTargetIDs.get(source)
        if targetID is not None:
            return BigWorld.entities.get(targetID)
        else:
            return

    def __switchPlayerTarget(self, source, targetID):
        target = BigWorld.entities.get(targetID)
        if target is None:
            targetID = None
        if self.__playerTargetIDs.get(source) == targetID:
            return
        else:
            prevTarget = self.__getPlayerAimedTarget(source)
            if targetID is None:
                self.__playerTargetIDs.pop(source, None)
            else:
                self.__playerTargetIDs[source] = targetID
            self.onPlayerTargetBlur(prevTarget, source)
            if target is not None:
                self.onPlayerTargetFocus(target, source)
            return

    def __latePlayerTargetFocus(self, handler):
        for source in (AimedTargetSource.CAMERA, AimedTargetSource.MARKER):
            target = self.__getPlayerAimedTarget(source)
            if target is not None:
                handler(target, source)

        return


class VehicleEventsDebugger(ClientEventsContainerDebugger):
    IGNORED_EVENTS = ClientEventsContainerDebugger.IGNORED_EVENTS + ('onAppearanceReady',
                                                                     'onAppearanceReset',
                                                                     'onCollectAmmoStates',
                                                                     'onCollectShotParams',
                                                                     'onCurrentShellChanged',
                                                                     'onDiscreteShotDone',
                                                                     'onShowDamageFromShot',
                                                                     'onVehicleHealthChanged',
                                                                     'onPlayerTargetFocus',
                                                                     'onPlayerTargetBlur')

    def __init__(self, events, vehicleID):
        super(VehicleEventsDebugger, self).__init__(events)
        self.__vehicleID = vehicleID

    def _getDebugPrefix(self):
        return ('[VEH_EVENT][{}]').format(self.__vehicleID)