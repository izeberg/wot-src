from __future__ import absolute_import
import weakref
from functools import partial
import BigWorld
from Event import Event, EventManager
from gui.impl import backport
from gui.impl.gen import R
from gui.shared.utils.functions import makeTooltip
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.gui.battle_control.interfaces import ILSRolePassivesBattleController
from last_stand.gui.ls_gui_constants import BATTLE_CTRL_ID
from last_stand.gui.role_passives.data import LSRolePassivesDataMixin, RolePassiveContext
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, List, Optional

class LSRolePassivesBattleController(LSRolePassivesDataMixin, ILSRolePassivesBattleController):
    _CONTEXT = RolePassiveContext.BATTLE
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(LSRolePassivesBattleController, self).__init__()
        self._eManager = EventManager()
        self.onPassiveStatusChanged = Event(self._eManager)
        self.onPassivesInvalidated = Event(self._eManager)
        self.__vehicleRef = None
        self.__liveBindings = []
        self.__lastStatuses = {}
        self.__boundGroups = None
        return

    def getControllerID(self):
        return BATTLE_CTRL_ID.LS_ROLE_PASSIVES_CTRL

    def getPlayerPassiveViews(self):
        vehicle = self.__boundVehicle()
        if vehicle is not None:
            return self.getPassiveViews(vehicle)
        else:
            return []

    def getPlayerPassiveView(self, group):
        vehicle = self.__boundVehicle()
        if vehicle is not None:
            return self.getPassiveView(vehicle, group)
        else:
            return

    def getPlayerPassiveStatus(self, group):
        vehicle = self.__boundVehicle()
        if vehicle is not None:
            return self.getPassiveStatus(vehicle, group)
        else:
            return

    def makeTooltipText(self, tooltipData):
        node = R.strings.last_stand_role_passives.role_passive.dyn(tooltipData['context']).dyn(tooltipData['group'])
        if not node.isValid():
            return ''
        header = backport.text(node.name())
        body = backport.text(node.description(), **tooltipData['params'])
        return makeTooltip(header, body)

    def startControl(self, *_):
        vehicleState = self.sessionProvider.shared.vehicleState
        if vehicleState is None:
            return
        else:
            vehicleState.onVehicleControlling += self.__onVehicleControlling
            vehicle = vehicleState.getControllingVehicle()
            if vehicle is not None:
                self.__bind(vehicle)
            return

    def stopControl(self):
        vehicleState = self.sessionProvider.shared.vehicleState
        if vehicleState is not None:
            vehicleState.onVehicleControlling -= self.__onVehicleControlling
        self.__unbind()
        self.__boundGroups = None
        self._eManager.clear()
        return

    @staticmethod
    def _isPlayerVehicle(vehicleID):
        player = BigWorld.player()
        return player is not None and vehicleID == player.playerVehicleID

    def _getVehicleType(self, vehicle):
        if vehicle is None:
            return
        else:
            return vehicle.typeDescriptor.type

    def _getRoleIconId(self, roleTag):
        return ('{}_24x24').format(roleTag)

    def __onVehicleControlling(self, vehicle):
        self.__bind(vehicle)

    def __bind(self, vehicle):
        self.__unbind()
        if not self._isPlayerVehicle(vehicle.id):
            return
        else:
            self.__vehicleRef = weakref.ref(vehicle)
            passives = self._getPassives(vehicle)
            groups = [ passive['group'] for passive in passives ]
            for group in groups:
                liveEvent = self.getLiveEvent(vehicle, group)
                if liveEvent is not None:
                    handler = partial(self.__pushStatus, group)
                    liveEvent += handler
                    self.__liveBindings.append((liveEvent, handler))

            newGroups = frozenset(groups)
            if newGroups != self.__boundGroups:
                self.__boundGroups = newGroups
                self.__lastStatuses = {group:self.getPassiveStatus(vehicle, group) for group in groups}
                self.onPassivesInvalidated()
            else:
                for group in groups:
                    self.__pushStatus(group)

            return

    def __unbind(self):
        for liveEvent, handler in self.__liveBindings:
            liveEvent -= handler

        self.__liveBindings = []
        self.__vehicleRef = None
        self.__lastStatuses = {}
        return

    def __pushStatus(self, group, *args, **kwargs):
        vehicle = self.__boundVehicle()
        if vehicle is None or not self._isPlayerVehicle(vehicle.id):
            return
        status = self.getPassiveStatus(vehicle, group)
        if self.__lastStatuses.get(group) == status:
            return
        else:
            self.__lastStatuses[group] = status
            self.onPassiveStatusChanged(vehicle, group)
            return

    def __boundVehicle(self):
        if self.__vehicleRef is not None:
            return self.__vehicleRef()
        else:
            return