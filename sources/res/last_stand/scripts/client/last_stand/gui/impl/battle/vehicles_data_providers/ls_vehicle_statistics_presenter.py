from __future__ import absolute_import
import typing, logging
from future.utils import itervalues
from last_stand.gui.impl.gen.view_models.views.battle.ls_battle_vehicle_statistics_model import LsBattleVehicleStatisticsModel, LsBattleVehicleStatisticModel
from gui.impl.pub.view_component import ViewComponent
from gui.shared.gui_items.Vehicle import Vehicle
if typing.TYPE_CHECKING:
    from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicles_filter_component import LSVehiclesFilterComponent
_logger = logging.getLogger(__name__)

class LSVehiclesStatisticsPresenter(ViewComponent[LsBattleVehicleStatisticsModel]):

    def __init__(self, vehiclesComponent):
        super(LSVehiclesStatisticsPresenter, self).__init__(model=LsBattleVehicleStatisticsModel)
        self._vehiclesComponent = vehiclesComponent

    @property
    def viewModel(self):
        return super(LSVehiclesStatisticsPresenter, self).getViewModel()

    def _getEvents(self):
        return (
         (
          self._vehiclesComponent.onDiff, self.__fillVehicles),
         (
          self._vehiclesComponent.onExtraDataDiff, self.__updateVehicleExtraDatas))

    def _onLoading(self, *args, **kwargs):
        super(LSVehiclesStatisticsPresenter, self)._onLoading(*args, **kwargs)
        self.__fillVehicles()

    def __fillVehicles(self, vehicles=None):
        if vehicles is None:
            vehicles = self._vehiclesComponent.vehicles
        self.__updateVehicles(vehicles)
        return

    def __updateVehicles(self, vehicles):
        with self.viewModel.transaction() as (model):
            statistics = model.getStatistics()
            for vehicle in itervalues(vehicles):
                vehStatisticmodel = LsBattleVehicleStatisticModel()
                vehStatisticmodel.setId(str(vehicle.intCD))
                vehStatisticmodel.setIntCD(vehicle.intCD)
                vehStatisticmodel.setElite(vehicle.isElite)
                extraData = self._vehiclesComponent.vehiclesExtraData.get(vehicle.intCD, {})
                isAbilitiesNotSet = extraData.get('isEquipmentEmpty', False)
                vehStatisticmodel.setIsAbilitiesNotSet(isAbilitiesNotSet)
                statistics.set(vehStatisticmodel.getId(), vehStatisticmodel)

    def __updateVehicleExtraDatas(self, vehicleExtraDatas):
        with self.viewModel.transaction() as (model):
            statistics = model.getStatistics()
            for intCD in vehicleExtraDatas:
                vehicle = statistics.get(str(intCD), None)
                if vehicle is None:
                    _logger.warning("Vehicle '%s' not found", intCD)
                    continue
                isAbilitiesNotSet = vehicleExtraDatas[intCD].get('isEquipmentEmpty', False)
                vehicle.setIsAbilitiesNotSet(isAbilitiesNotSet)
                statistics.set(str(intCD), vehicle)

        return