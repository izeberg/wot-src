from __future__ import absolute_import
import typing, BigWorld
from debug_utils import LOG_WARNING
from gui.hangar_cameras.hangar_camera_common import CameraRelatedEvents
from gui.shared import EVENT_BUS_SCOPE, g_eventBus
if typing.TYPE_CHECKING:
    from typing import Callable
LOAD_WAIT_TIMEOUT = 10.0

def isHangarModelLoaded(appearance):
    return getattr(getattr(appearance, 'loadState', None), 'isLoaded', False)


class HangarModelWatcher(object):

    def __init__(self, onUnloading, onLoaded, getEntity):
        self.__onUnloading = onUnloading
        self.__onLoaded = onLoaded
        self.__getEntity = getEntity
        self.__isListening = False
        self.__waitCallback = None
        self.__waitDeadline = 0.0
        return

    def start(self):
        if not self.__isListening:
            self.__isListening = True
            g_eventBus.addListener(CameraRelatedEvents.VEHICLE_LOADING, self.__onVehicleLoading, scope=EVENT_BUS_SCOPE.DEFAULT)

    def stop(self):
        self.__cancelWait()
        if self.__isListening:
            self.__isListening = False
            g_eventBus.removeListener(CameraRelatedEvents.VEHICLE_LOADING, self.__onVehicleLoading, scope=EVENT_BUS_SCOPE.DEFAULT)

    def destroy(self):
        self.stop()
        self.__onUnloading = None
        self.__onLoaded = None
        self.__getEntity = None
        return

    def __onVehicleLoading(self, event):
        entity = self.__getEntity()
        if entity is None or event.ctx.get('vEntityId') != entity.id:
            return
        self.__cancelWait()
        if event.ctx.get('started'):
            self.__onUnloading()
        else:
            self.__waitDeadline = BigWorld.time() + LOAD_WAIT_TIMEOUT
            self.__waitCallback = BigWorld.callback(0.0, self.__onWaitTick)
        return

    def __onWaitTick(self):
        self.__waitCallback = None
        entity = self.__getEntity()
        if entity is None:
            return
        else:
            if isHangarModelLoaded(entity.appearance):
                self.__onLoaded()
            elif BigWorld.time() > self.__waitDeadline:
                descriptor = entity.typeDescriptor
                intCD = descriptor.type.compactDescr if descriptor is not None else None
                LOG_WARNING(('[HotNCold] hangar {} intCD={}: model not loaded {:.1f} s after its resources; nothing shown until the next build').format(type(entity).__name__, intCD, LOAD_WAIT_TIMEOUT))
            else:
                self.__waitCallback = BigWorld.callback(0.0, self.__onWaitTick)
            return

    def __cancelWait(self):
        if self.__waitCallback is not None:
            BigWorld.cancelCallback(self.__waitCallback)
            self.__waitCallback = None
        return