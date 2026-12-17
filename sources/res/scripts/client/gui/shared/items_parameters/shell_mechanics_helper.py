from __future__ import absolute_import
import typing
from enum import Enum
from gui.shared.items_parameters import params_helper
from items.utils import getVehicleDescriptorWithoutMechanic
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.mechanics.mechanic_helpers import getVehicleDescrMechanicParams, hasVehicleDescrMechanic
if typing.TYPE_CHECKING:
    from typing import Any, Callable, Dict, List, Optional, Tuple
    from gui.shared.gui_items.Vehicle import Vehicle
    from gui.shared.gui_items.vehicle_modules import Shell
    from items.components.shared_components import ReplaceableStacksParams
    from items.vehicle_mechanics_types import VehicleMechanicKey
    from items.vehicles import VehicleDescriptor

class ShellMechanicState(int, Enum):
    UNDEFINED = 0
    ON = 1
    OFF = 2


def getShellParameters(vehicle, shell):
    vehicleDescr = vehicle.descriptor
    mechanic = next(shell.getMechanics(vehicleDescr), None)
    handler = _MECHANICS_PARAMS_HANDLERS.get(mechanic, _getDefaultShellParams)
    parameters = handler(shell, vehicle)
    return (mechanic, parameters)


def _getDefaultShellMechanic(vehicleDescr):
    mechanics = (m for m in _MECHANICS_PARAMS_HANDLERS if hasVehicleDescrMechanic(vehicleDescr, m))
    return next(mechanics, None)


def _getDefaultShellParams(shell, vehicle):
    return [
     (
      ShellMechanicState.UNDEFINED, params_helper.getParameters(shell, vehicle.descriptor))]


def _getLowChargeParams(shell, vehicle):
    vehicleDescr = vehicle.descriptor
    params = [
     (
      ShellMechanicState.OFF, params_helper.getParameters(shell, vehicleDescr.defaultVehicleDescr)),
     (
      ShellMechanicState.ON, params_helper.getParameters(shell, vehicleDescr.siegeVehicleDescr))]
    return params


def _getSwitchedParams(shell, vehicle):
    vehicleDescr = vehicle.descriptor
    params = [
     (
      ShellMechanicState.OFF, params_helper.getParameters(shell, vehicleDescr)),
     (
      ShellMechanicState.ON, params_helper.getParameters(shell, vehicleDescr.siegeVehicleDescr))]
    return params


def _getShellCalibrationParams(shell, vehicle):
    vehicleDescrWithoutMechanic = getVehicleDescriptorWithoutMechanic(vehicle.descriptor, VehicleMechanicKeys.SHELL_CALIBRATION)
    vehicleDescr = vehicle.descriptor
    params = [
     (
      ShellMechanicState.OFF, params_helper.getParameters(shell, vehicleDescrWithoutMechanic)),
     (
      ShellMechanicState.ON, params_helper.getParameters(shell, vehicleDescr))]
    return params


def _getBustleFeedParams(shell, vehicle):
    vehicleDescr = vehicle.descriptor.defaultVehicleDescr
    vehicleDescrWithoutMechanics = getVehicleDescriptorWithoutMechanic(vehicleDescr, VehicleMechanicKeys.BUSTLE_FEED)
    params = [
     (
      ShellMechanicState.OFF, params_helper.getParameters(shell, vehicleDescrWithoutMechanics)),
     (
      ShellMechanicState.ON, params_helper.getParameters(shell, vehicleDescr))]
    return params


def _getMenacingGazeParams(shell, vehicle):
    baseParams = params_helper.getParameters(shell, vehicle.descriptor)
    boostedParams = dict(baseParams)
    stageDamages = baseParams.get('menacingGazeStageDamages')
    if stageDamages:
        minDamage, maxDamage = min(stageDamages), max(stageDamages)
        boostedParams['avgDamage'] = [minDamage] if minDamage == maxDamage else [minDamage, maxDamage]
    return [
     (
      ShellMechanicState.OFF, baseParams),
     (
      ShellMechanicState.ON, boostedParams)]


def _getReplaceableStacksParams(shell, vehicle):
    baseParams = params_helper.getParameters(shell, vehicle.descriptor)
    boostedParams = dict(baseParams)
    mechanicParams = getVehicleDescrMechanicParams(vehicle.descriptor, VehicleMechanicKeys.REPLACEABLE_STACKS)
    if mechanicParams is not None:
        boostedParams['avgDamage'] += mechanicParams.maxStacks * mechanicParams.damageBonus
        boostedParams['avgPiercingPower'] += mechanicParams.maxStacks * mechanicParams.penetrationBonus
    return [
     (
      ShellMechanicState.OFF, baseParams),
     (
      ShellMechanicState.ON, boostedParams)]


_MECHANICS_PARAMS_HANDLERS = {VehicleMechanicKeys.LOW_CHARGE_SHOT: _getLowChargeParams, 
   VehicleMechanicKeys.SHELL_PARAMS_SWITCHER: _getSwitchedParams, 
   VehicleMechanicKeys.SHELL_CALIBRATION: _getShellCalibrationParams, 
   VehicleMechanicKeys.BUSTLE_FEED: _getBustleFeedParams, 
   VehicleMechanicKeys.MENACING_GAZE: _getMenacingGazeParams, 
   VehicleMechanicKeys.REPLACEABLE_STACKS: _getReplaceableStacksParams}