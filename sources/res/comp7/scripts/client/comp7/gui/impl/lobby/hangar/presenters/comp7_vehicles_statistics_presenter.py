from __future__ import absolute_import
import typing
from comp7.gui.impl.lobby.comp7_helpers.comp7_vehicle_status import getComp7VehicleStatus
from gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter import VehiclesStatisticsPresenter
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

class Comp7VehiclesStatisticsPresenter(VehiclesStatisticsPresenter):

    def _getVehicleStatus(self, vehicle):
        vState, vStateLvl = super(Comp7VehiclesStatisticsPresenter, self)._getVehicleStatus(vehicle)
        return getComp7VehicleStatus(vehicle, vState, vStateLvl)