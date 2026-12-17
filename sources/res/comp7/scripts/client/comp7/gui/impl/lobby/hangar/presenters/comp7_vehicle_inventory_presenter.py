from __future__ import absolute_import
from comp7.gui.impl.lobby.tooltips.comp7_carousel_tooltip_view import Comp7CarouselVehicleTooltipView
from gui.impl.gen import R
from gui.impl.lobby.hangar.presenters.vehicle_inventory_presenter import VehicleInventoryPresenter

class Comp7VehicleInventoryPresenter(VehicleInventoryPresenter):

    def createToolTipContent(self, event, contentID):
        if contentID == R.views.mono.hangar.vehicle_tooltip():
            return Comp7CarouselVehicleTooltipView(event.getArgument('inventoryId'))
        return super(Comp7VehicleInventoryPresenter, self).createToolTipContent(event=event, contentID=contentID)