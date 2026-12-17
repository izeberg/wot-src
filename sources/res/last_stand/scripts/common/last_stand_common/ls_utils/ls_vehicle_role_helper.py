from __future__ import absolute_import
from last_stand_common.last_stand_constants import ENEMY_ROLE_TAG_PREFIX, PLAYER_ROLE_TAG_PREFIX
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Optional
    from items.vehicles import VehicleType
_ENEMY_ROLE_PREFIX_LEN = len(ENEMY_ROLE_TAG_PREFIX)
g_vehicleRoleHelper = None

def getVehicleRole(vehicleType):
    return g_vehicleRoleHelper.getVehicleRole(vehicleType)


def getPlayerVehicleRole(vehicleType):
    return g_vehicleRoleHelper.getPlayerVehicleRole(vehicleType)


class LSVehicleRoleHelper(object):

    def __init__(self, *args, **kwargs):
        super(LSVehicleRoleHelper, self).__init__(*args, **kwargs)
        self.__vehicleRoles = {}
        self.__playerVehicleRoles = {}

    def getVehicleRole(self, vehicleType):
        compactDescr = vehicleType.compactDescr
        cached = self.__vehicleRoles.get(compactDescr)
        if cached is not None:
            return self.__getReturnValue(cached)
        else:
            role = self.__extractEnemyRole(vehicleType)
            self.__vehicleRoles[compactDescr] = role
            return self.__getReturnValue(role)

    def getPlayerVehicleRole(self, vehicleType):
        compactDescr = vehicleType.compactDescr
        cached = self.__playerVehicleRoles.get(compactDescr)
        if cached is not None:
            return self.__getReturnValue(cached)
        else:
            role = self.__extractPlayerRole(vehicleType)
            self.__playerVehicleRoles[compactDescr] = role
            return self.__getReturnValue(role)

    @staticmethod
    def __extractEnemyRole(vehicleType):
        for tag in vehicleType.tags:
            if tag.startswith(ENEMY_ROLE_TAG_PREFIX):
                return tag[_ENEMY_ROLE_PREFIX_LEN:]

        return ''

    @staticmethod
    def __extractPlayerRole(vehicleType):
        for tag in vehicleType.tags:
            if tag.startswith(PLAYER_ROLE_TAG_PREFIX):
                return tag

        return ''

    @staticmethod
    def __getReturnValue(role):
        if role is None or role == '':
            return
        return role


g_vehicleRoleHelper = LSVehicleRoleHelper()