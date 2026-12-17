from __future__ import absolute_import
import typing, CGF
from CurrentVehicle import g_currentPreviewVehicle, g_currentVehicle
from constants import QUEUE_TYPE
from gui.prb_control.entities.listener import IGlobalListener
from helpers import dependency
from skeletons.gui.customization import ICustomizationService
from skeletons.gui.shared.utils import IHangarSpace
from fun_random.gui.feature.util.fun_mixins import FunSubModesWatcher
from hot_n_cold.hot_n_cold_hangar_platoon import HotNColdHangarPlatoon
from hot_n_cold.hot_n_cold_hangar_tank_look import HotNColdHangarTankLook
from hot_n_cold.skeletons.hangar_preview import IHotNColdHangarPreview
from hot_n_cold_constants import HOT_N_COLD_ATTACHMENT_PREFAB, HOT_N_COLD_GLOW_COLD_PREFAB, FunSubModeImpl
if typing.TYPE_CHECKING:
    from typing import Optional
_PREFABS = [
 HOT_N_COLD_ATTACHMENT_PREFAB, HOT_N_COLD_GLOW_COLD_PREFAB]

class HotNColdHangarPreview(IHotNColdHangarPreview, IGlobalListener, FunSubModesWatcher):
    __hangarSpace = dependency.descriptor(IHangarSpace)
    __customizationService = dependency.descriptor(ICustomizationService)

    def __init__(self):
        super(HotNColdHangarPreview, self).__init__()
        self.__isHooked = False
        self.__isListening = False
        self.__isPrefabCached = False
        self.__isCustomizationShown = False
        self.__look = HotNColdHangarTankLook(self.__hangarVehicle, self.__canShowHangarVehicleLook)
        self.__platoon = HotNColdHangarPlatoon(self.__canShowALook)

    @property
    def look(self):
        return self.__look

    def fini(self):
        self.__look.release()
        self.__platoon.release()
        self.__releasePrefabs()

    def onLobbyInited(self, event):
        super(HotNColdHangarPreview, self).onLobbyInited(event)
        self.__hook()

    def onAccountBecomeNonPlayer(self):
        super(HotNColdHangarPreview, self).onAccountBecomeNonPlayer()
        self.__unhook()

    def onPrbEntitySwitched(self):
        self.__refresh()

    def __hook(self):
        if self.__isHooked:
            return
        self.__isHooked = True
        self.__hangarSpace.onSpaceCreate += self.__onSpaceCreate
        self.__hangarSpace.onSpaceDestroy += self.__onSpaceDestroy
        self.__customizationService.onVisibilityChanged += self.__onCustomizationVisibilityChanged
        if self.__hangarSpace.spaceInited:
            self.__onSpaceCreate()

    def __unhook(self):
        if self.__isHooked:
            self.__isHooked = False
            self.__hangarSpace.onSpaceCreate -= self.__onSpaceCreate
            self.__hangarSpace.onSpaceDestroy -= self.__onSpaceDestroy
            self.__customizationService.onVisibilityChanged -= self.__onCustomizationVisibilityChanged
        self.__isCustomizationShown = False
        self.__onSpaceDestroy()

    def __onSpaceCreate(self):
        if self.__isListening:
            return
        self.__isListening = True
        self.startGlobalListening()
        self.startSubSelectionListening(self.__onSubSelection)
        self.__refresh()

    def __onSpaceDestroy(self, *_args):
        self.__stop()
        if self.__isListening:
            self.__isListening = False
            self.stopSubSelectionListening(self.__onSubSelection)
            self.stopGlobalListening()

    def __onSubSelection(self, *_args, **_kwargs):
        self.__refresh()

    def __onCustomizationVisibilityChanged(self, isVisible):
        self.__isCustomizationShown = isVisible
        if isVisible:
            self.__hideAll()
        else:
            self.__refresh()

    def __isActive(self):
        dispatcher = self.prbDispatcher
        if dispatcher is None or not dispatcher.getFunctionalState().isQueueSelected(QUEUE_TYPE.FUN_RANDOM):
            return False
        subMode = self.getDesiredSubMode()
        return subMode is not None and subMode.getSubModeImpl() == FunSubModeImpl.HOT_N_COLD

    def __refresh(self):
        if self.__isActive():
            self.__look.follow()
            self.__cachePrefabs()
            self.__look.show()
            if self.__isListening:
                self.__platoon.follow()
        else:
            self.__stop()

    def __stop(self):
        self.__look.unfollow()
        self.__hideAll()
        self.__platoon.release()
        self.__releasePrefabs()

    def __hangarVehicle(self):
        return self.__hangarSpace.getVehicleEntity()

    def __canShowHangarVehicleLook(self):
        return g_currentVehicle.isPresent() and not g_currentPreviewVehicle.isPresent() and self.__canShowALook()

    def __canShowALook(self):
        return self.__isActive() and not self.__isCustomizationShown

    def __hideAll(self):
        self.__look.hide()
        self.__platoon.hide()

    def __cachePrefabs(self):
        if not self.__isPrefabCached:
            self.__isPrefabCached = True
            CGF.cachePrefabs(_PREFABS)

    def __releasePrefabs(self):
        if self.__isPrefabCached:
            self.__isPrefabCached = False
            CGF.removePrefabsFromCache(_PREFABS)