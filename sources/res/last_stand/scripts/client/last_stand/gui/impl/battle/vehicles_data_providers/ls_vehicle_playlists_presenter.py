from __future__ import absolute_import
from gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter import VehiclePlaylistsPresenter
from helpers import dependency
from skeletons.gui.game_control import IVehiclePlaylistsController

class LSVehiclePlaylistsPresenter(VehiclePlaylistsPresenter):
    __vehiclePlaylistsCtrl = dependency.descriptor(IVehiclePlaylistsController)

    def _setSelectedID(self, plID):
        return self.__vehiclePlaylistsCtrl.isEnabled