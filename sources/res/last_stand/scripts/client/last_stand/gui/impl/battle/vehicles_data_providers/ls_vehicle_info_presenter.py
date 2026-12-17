from __future__ import absolute_import
import typing
from constants import ROLE_TYPE_TO_LABEL
from gui.impl.lobby.common.presenters.vehicles_info_presenter import VehiclesInfoPresenter
if typing.TYPE_CHECKING:
    from gui.shared.gui_items import Vehicle

class LSVehiclesInfoPresenter(VehiclesInfoPresenter):

    def _toModelItem(self, vehicle):
        modelItem = super(LSVehiclesInfoPresenter, self)._toModelItem(vehicle)
        modelItem['roleLabel'] = ROLE_TYPE_TO_LABEL[vehicle.role]
        return modelItem