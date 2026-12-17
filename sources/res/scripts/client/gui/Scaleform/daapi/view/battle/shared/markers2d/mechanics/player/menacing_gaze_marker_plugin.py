from __future__ import absolute_import
import typing
from constants import MENACING_GAZE_MARK_STATE
from events_handler import eventHandler
from gui.Scaleform.daapi.view.battle.shared.markers2d.mechanics.player.player_mechanic_plugin import VehicleMechanicPlayerMarkerPlugin
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater import IMechanicPassengerView, VehicleMechanicPassengerUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from typing import Dict, List, Optional
    from MenacingGazeController import MenacingGazeState, MenacingGazeMarkState
    from gui.veh_mechanics.battle.updaters.updaters_common import IViewUpdater
    from gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins import VehicleMarkerPlugin

class MenacingGazePlayerMarkerPlugin(VehicleMechanicPlayerMarkerPlugin, IMechanicStatesListenerLogic, IMechanicPassengerView):
    _VEHICLE_MECHANIC = VehicleMechanicKeys.MENACING_GAZE

    def __init__(self, parentObj):
        super(MenacingGazePlayerMarkerPlugin, self).__init__(parentObj)
        self.__visibleForPassenger = False
        self.__markInfo = None
        return

    @eventHandler
    def onStatePrepared(self, state):
        self.__invalidateState(state.mark)

    @eventHandler
    def onStateTransition(self, prevState, newState):
        self.__invalidateState(newState.mark)

    def setVisibleForPassenger(self, visibleForPassenger):
        isForce = not self.__visibleForPassenger and visibleForPassenger
        self.__visibleForPassenger = visibleForPassenger
        self.__invalidateLastMarker(isForce)

    def _getViewUpdaters(self):
        return [
         VehicleMechanicStatesUpdater(self._VEHICLE_MECHANIC, self),
         VehicleMechanicPassengerUpdater(self._VEHICLE_MECHANIC, self)]

    def _clearState(self):
        self.__removeMarker(self.__markInfo)
        self.__markInfo = None
        self.__visibleForPassenger = False
        return

    def __invalidateLastMarker(self, isForce):
        if self.__markInfo is not None:
            self.__invalidateState(self.__markInfo, isForce)
        return

    def __invalidateState(self, markInfo, isForce=False):
        if self.__visibleForPassenger and markInfo.stateID != MENACING_GAZE_MARK_STATE.NOT_MARKED:
            if isForce or self.__markInfo is None or markInfo.targetID != self.__markInfo.targetID:
                self.__showMarker(markInfo)
            elif markInfo.stateID != self.__markInfo.stateID:
                self.__invalidateMarker(markInfo, {'duration': markInfo.markExpiryLeft})
        else:
            self.__removeMarker(self.__markInfo)
        self.__markInfo = markInfo
        return

    def __showMarker(self, markInfo):
        self.__removeMarker(self.__markInfo)
        self.__invalidateMarker(markInfo, {'duration': markInfo.markExpiryLeft, 'animated': False, 'blinkAnim': False})

    def __removeMarker(self, markInfo):
        self.__invalidateMarker(markInfo, {'duration': 0.0})

    def __invalidateMarker(self, markInfo, value):
        vehicleMarkerPlugin = self.parentObj
        if markInfo and vehicleMarkerPlugin:
            value['showCountdown'] = markInfo.stateID == MENACING_GAZE_MARK_STATE.DECREASE
            vehicleMarkerPlugin.updateMechanicMarker(markInfo.targetID, self._VEHICLE_MECHANIC, value)