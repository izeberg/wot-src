from __future__ import absolute_import
import typing
from frameworks.wulf import ViewStatus
from fun_random.gui.feature.sub_modes.base_sub_mode import FunBaseSubMode
from gui.impl.gen import R
from helpers import dependency
from skeletons.gui.impl import IGuiLoader
from skeletons.gui.shared.gui_items import IGuiItemsFactory
from hot_n_cold_common.hot_n_cold_config import hotNColdConfigSchema
from hot_n_cold.gui.fun_random.sub_modes.hot_n_cold_modifiers_data_provider import HotNColdModifiersDataProvider
if typing.TYPE_CHECKING:
    from items.vehicles import VehicleDescrType
    from vehicle_outfit.outfit import Outfit

class HotNColdSubMode(FunBaseSubMode):
    _CONFIGURATION_PATH = 'hot_n_cold/gui/configs/gamemodes/fun_sub_modes/fun_sub_mode_hot_n_cold.xml'
    __guiLoader = dependency.descriptor(IGuiLoader)
    __itemsFactory = dependency.descriptor(IGuiItemsFactory)

    def __init__(self, subModeSettings):
        super(HotNColdSubMode, self).__init__(subModeSettings)
        self.__hangarModifiersProvider = None
        return

    def init(self):
        super(HotNColdSubMode, self).init()
        if self.__guiLoader.windowsManager is not None:
            self.__guiLoader.windowsManager.onViewStatusChanged += self.__onViewStatusChanged
        return

    def destroy(self):
        if self.__guiLoader.windowsManager is not None:
            self.__guiLoader.windowsManager.onViewStatusChanged -= self.__onViewStatusChanged
        self.__hangarModifiersProvider = None
        super(HotNColdSubMode, self).destroy()
        return

    def getHangarVehicleOutfit(self, vehicleDescr):
        return self.__itemsFactory.createOutfit(vehicleCD=vehicleDescr.makeCompactDescr())

    def getModifiersDataProvider(self):
        if self.__hangarModifiersProvider is None:
            self.__takeModifiersSnapshot()
        return self.__hangarModifiersProvider

    def __takeModifiersSnapshot(self):
        self.__hangarModifiersProvider = HotNColdModifiersDataProvider(self.getSettings().client.battleModifiersDescr, hotNColdConfigSchema.getModel())

    def __onViewStatusChanged(self, viewID, status):
        if status != ViewStatus.LOADING:
            return
        else:
            view = self.__guiLoader.windowsManager.getView(viewID)
            if view is not None and view.layoutID == R.views.fun_random.mono.lobby.hangar():
                self.__takeModifiersSnapshot()
            return