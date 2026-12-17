from __future__ import absolute_import
import typing
from gui.shared.gui_items.vehicle_mechanics.factories.base_factory import BaseMechanicFactory
from gui.shared.items_parameters.functions import getBustleFeedModifiedShells, getReplaceableStacksShells, getShellCalibrationShells, getShellParamsSwitcherModifiedShells
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.mechanics.mechanic_helpers import hasVehicleDescrMechanic
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.vehicle_modules import Shell
    from items.vehicle_mechanics_types import VehicleMechanicKey
    from items.vehicles import VehicleDescriptor
_SHELL_MODIFICATION_MECHANICS_GETTERS = {VehicleMechanicKeys.SHELL_PARAMS_SWITCHER: getShellParamsSwitcherModifiedShells, 
   VehicleMechanicKeys.SHELL_CALIBRATION: getShellCalibrationShells, 
   VehicleMechanicKeys.BUSTLE_FEED: getBustleFeedModifiedShells, 
   VehicleMechanicKeys.REPLACEABLE_STACKS: getReplaceableStacksShells}

def _hasShellMechanics(descriptor, shell, mechanic):
    getter = _SHELL_MODIFICATION_MECHANICS_GETTERS.get(mechanic)
    if getter is None or not hasVehicleDescrMechanic(descriptor, mechanic):
        return False
    return shell.intCD in getter(descriptor)


class ShellMechanicFactory(BaseMechanicFactory):

    @classmethod
    def _getMechanicsChecks(cls, guiItem, vehDescr):
        return [
         (
          hasVehicleDescrMechanic(vehDescr, VehicleMechanicKeys.LOW_CHARGE_SHOT),
          VehicleMechanicKeys.LOW_CHARGE_SHOT),
         (
          hasVehicleDescrMechanic(vehDescr, VehicleMechanicKeys.MENACING_GAZE),
          VehicleMechanicKeys.MENACING_GAZE),
         (
          _hasShellMechanics(vehDescr, guiItem, VehicleMechanicKeys.SHELL_CALIBRATION),
          VehicleMechanicKeys.SHELL_CALIBRATION),
         (
          _hasShellMechanics(vehDescr, guiItem, VehicleMechanicKeys.BUSTLE_FEED), VehicleMechanicKeys.BUSTLE_FEED),
         (
          _hasShellMechanics(vehDescr, guiItem, VehicleMechanicKeys.SHELL_PARAMS_SWITCHER),
          VehicleMechanicKeys.SHELL_PARAMS_SWITCHER),
         (
          _hasShellMechanics(vehDescr, guiItem, VehicleMechanicKeys.REPLACEABLE_STACKS),
          VehicleMechanicKeys.REPLACEABLE_STACKS)]