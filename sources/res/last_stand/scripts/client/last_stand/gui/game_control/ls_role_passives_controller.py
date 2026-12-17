from __future__ import absolute_import
import Event
from CurrentVehicle import g_currentVehicle
from last_stand_common.last_stand_constants import LAST_STAND_ROLE_PASSIVE_PARAMS_KEY
from last_stand.skeletons.ls_role_passives_controller import ILSRolePassivesController
from last_stand.gui.role_passives.data import LSRolePassivesDataMixin, RolePassiveContext

class LSRolePassivesController(LSRolePassivesDataMixin, ILSRolePassivesController):
    _CONTEXT = RolePassiveContext.LOBBY

    def __init__(self):
        super(LSRolePassivesController, self).__init__()
        self.onSettingsUpdate = Event.Event()
        self.__serverSettings = None
        return

    def fini(self):
        self.onSettingsUpdate.clear()
        self.__unsubscribe()
        super(LSRolePassivesController, self).fini()

    def onAccountBecomePlayer(self):
        super(LSRolePassivesController, self).onAccountBecomePlayer()
        self.__subscribe(self._lobbyContext.getServerSettings())

    def onAvatarBecomePlayer(self):
        self.__unsubscribe()
        super(LSRolePassivesController, self).onAvatarBecomePlayer()

    def onDisconnected(self):
        self.__unsubscribe()
        super(LSRolePassivesController, self).onDisconnected()

    def getCurrentPassiveViews(self):
        return self.getPassiveViews(g_currentVehicle.item)

    def getCurrentPassiveView(self, group):
        return self.getPassiveView(g_currentVehicle.item, group)

    def getCurrentPassiveStatus(self, group):
        return self.getPassiveStatus(g_currentVehicle.item, group)

    def _getVehicleType(self, vehicle):
        if vehicle is None:
            return
        else:
            return vehicle.descriptor.type

    def __subscribe(self, serverSettings):
        self.__unsubscribe()
        self.__serverSettings = serverSettings
        self.__serverSettings.onServerSettingsChange += self.__onServerSettingsChanged

    def __unsubscribe(self):
        if self.__serverSettings is not None:
            self.__serverSettings.onServerSettingsChange -= self.__onServerSettingsChanged
            self.__serverSettings = None
        return

    def __onServerSettingsChanged(self, diff):
        if LAST_STAND_ROLE_PASSIVE_PARAMS_KEY in diff:
            self.onSettingsUpdate()