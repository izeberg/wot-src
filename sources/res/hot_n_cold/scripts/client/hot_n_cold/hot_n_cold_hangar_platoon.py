from __future__ import absolute_import
import typing, weakref, BigWorld
from gui.shared import EVENT_BUS_SCOPE, g_eventBus
from gui.shared.events import HangarVehicleEvent
from hot_n_cold.hot_n_cold_hangar_tank_look import HotNColdHangarTankLook
if typing.TYPE_CHECKING:
    from typing import Callable, Dict

class HotNColdHangarPlatoon(object):

    def __init__(self, canShow):
        self.__canShow = canShow
        self.__isFollowing = False
        self.__looks = {}

    def follow(self):
        if not self.__isFollowing:
            self.__isFollowing = True
            g_eventBus.addListener(HangarVehicleEvent.ON_PLATOON_TANK_LOADED, self.__onTankLoaded, scope=EVENT_BUS_SCOPE.LOBBY)
            g_eventBus.addListener(HangarVehicleEvent.ON_PLATOON_TANK_DESTROY, self.__onTankDestroy, scope=EVENT_BUS_SCOPE.LOBBY)
            for entity in BigWorld.entities.valuesOfType('PlatoonTank'):
                if entity.isVehicleLoaded:
                    self.__look(entity)

        for look in list(self.__looks.values()):
            look.show()

    def hide(self):
        for look in list(self.__looks.values()):
            look.hide()

    def release(self):
        if self.__isFollowing:
            self.__isFollowing = False
            g_eventBus.removeListener(HangarVehicleEvent.ON_PLATOON_TANK_LOADED, self.__onTankLoaded, scope=EVENT_BUS_SCOPE.LOBBY)
            g_eventBus.removeListener(HangarVehicleEvent.ON_PLATOON_TANK_DESTROY, self.__onTankDestroy, scope=EVENT_BUS_SCOPE.LOBBY)
        looks, self.__looks = self.__looks, {}
        for look in looks.values():
            look.release()

    def __look(self, entity):
        look = self.__looks.get(entity.id)
        if look is None:
            tank = weakref.ref(entity)
            look = HotNColdHangarTankLook(tank, self.__canShow)
            look.follow()
            self.__looks[entity.id] = look
        return look

    def __onTankLoaded(self, event):
        self.__look(event.ctx['entity']).show()

    def __onTankDestroy(self, event):
        look = self.__looks.pop(event.ctx['entity'].id, None)
        if look is not None:
            look.release()
        return