from __future__ import absolute_import
import typing
from CurrentVehicle import g_currentVehicle
from gui.shared.gui_items.Vehicle import Vehicle
_INFO_STATES = (
 Vehicle.VEHICLE_STATE.UNDAMAGED, Vehicle.VEHICLE_STATE.ROTATION_GROUP_UNLOCKED)

def getComp7VehicleStatus(vehicle, vState, vStateLvl):
    if vState != Vehicle.VEHICLE_STATE.IN_PREBATTLE or vehicle.invID == g_currentVehicle.invID:
        return (vState, vStateLvl)
    vState = vehicle.checkUndamagedState(vehicle.modelState)
    if vState in _INFO_STATES:
        return (vState, Vehicle.VEHICLE_STATE_LEVEL.INFO)
    return (
     vState, Vehicle.VEHICLE_STATE_LEVEL.CRITICAL)