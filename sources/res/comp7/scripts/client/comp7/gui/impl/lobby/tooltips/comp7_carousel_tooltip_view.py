from __future__ import absolute_import
import typing
from comp7.gui.impl.lobby.comp7_helpers.comp7_vehicle_status import getComp7VehicleStatus
from gui.impl.lobby.tooltips.carousel_vehicle_tooltip import CarouselVehicleTooltipView
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

class Comp7CarouselVehicleTooltipView(CarouselVehicleTooltipView):

    def _getVehicleStatus(self, vehicle):
        vState, vStateLvl = super(Comp7CarouselVehicleTooltipView, self)._getVehicleStatus(vehicle)
        return getComp7VehicleStatus(vehicle, vState, vStateLvl)