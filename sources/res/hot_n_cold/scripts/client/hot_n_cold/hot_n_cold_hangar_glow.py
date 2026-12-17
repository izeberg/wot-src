from __future__ import absolute_import
import typing
from functools import partial
import CGF
from debug_utils import LOG_ERROR
from vehicle_systems.model_assembler import loadAppearancePrefab
from hot_n_cold.cgf.glow_blend import readGlowParams
from hot_n_cold.cgf.glow_material import findVehicleModel, setGlowShaders, writeGlowParams
from hot_n_cold_common.cgf_components import CustomEmissionComponent
from hot_n_cold_constants import HOT_N_COLD_GLOW_COLD_PREFAB
if typing.TYPE_CHECKING:
    from typing import Callable

class HotNColdHangarGlow(object):

    def __init__(self, getEntity):
        self.__getEntity = getEntity
        self.__loadID = 0
        self.__isShown = False
        self.__root = None
        self.__coldParams = None
        return

    def show(self):
        self.pause()
        self.__removeColdLook()
        self.__isShown = True
        loadAppearancePrefab(HOT_N_COLD_GLOW_COLD_PREFAB, self.__getEntity().appearance, postLoadCallback=partial(self.__onColdLookLoaded, self.__loadID))
        if self.__coldParams is not None:
            self.write(self.__coldParams)
        return

    def pause(self):
        self.__loadID += 1

    def hide(self):
        wasShown = self.__isShown
        self.release()
        if wasShown:
            self.__restoreStockShaders()

    def release(self):
        self.pause()
        self.__removeColdLook()
        self.__isShown = False

    def write(self, params):
        entity = self.__getEntity()
        model = findVehicleModel(entity)
        if model is not None:
            setGlowShaders(entity)
            writeGlowParams(model, params)
        return

    def __onColdLookLoaded(self, loadID, root, objects_, queue):
        if loadID != self.__loadID:
            return False
        self.__root = queue.gameObject(root)
        if not queue.hasComponent(root, CustomEmissionComponent):
            LOG_ERROR(('[HotNCold] {} has no CustomEmissionComponent; hangar tank unlit').format(HOT_N_COLD_GLOW_COLD_PREFAB))
            return True
        self.__coldParams = readGlowParams(queue.component(root, CustomEmissionComponent))
        self.write(self.__coldParams)
        return True

    def __removeColdLook(self):
        root, self.__root = self.__root, None
        if root is not None and root.valid:
            CGF.removeGameObject(root)
        return

    def __restoreStockShaders(self):
        entity = self.__getEntity()
        if getattr(entity, 'appearance', None) is not None:
            setGlowShaders(entity, '')
        return