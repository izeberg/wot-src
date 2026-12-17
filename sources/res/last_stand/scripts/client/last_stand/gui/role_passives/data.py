from __future__ import absolute_import
from gui.impl import backport
from helpers import dependency
from skeletons.gui.lobby_context import ILobbyContext
from last_stand_common.last_stand_constants import LAST_STAND_ROLE_PASSIVE_PARAMS_KEY
from last_stand_common.ls_utils.ls_vehicle_role_helper import getPlayerVehicleRole
from last_stand.gui.role_passives.providers import getProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, List, Optional
    from Event import Event
    from items.vehicles import VehicleType
    from last_stand.gui.role_passives.providers import RolePassiveViewProvider

class RolePassiveContext(object):
    LOBBY = 'lobby'
    BATTLE = 'battle'


class LSRolePassivesDataMixin(object):
    _CONTEXT = None
    _lobbyContext = dependency.descriptor(ILobbyContext)

    def isRolePassivesEnabled(self):
        return self._getGameParams().get('isEnabled', False)

    def hasRolePassive(self, vehicle):
        return bool(self._getPassives(vehicle))

    def getComponentGroups(self, vehicle):
        return [ passive['group'] for passive in self._getPassives(vehicle) ]

    def getParams(self, vehicle, group):
        passive = self._getPassive(vehicle, group)
        if passive:
            return passive['params']
        return {}

    def getTooltipData(self, vehicle, group, additionalContext=None):
        passive = self._getPassive(vehicle, group)
        if not passive:
            return None
        else:
            return self._buildTooltip(passive['group'], passive.get('params', {}), additionalContext)

    def getLiveEvent(self, vehicle, group):
        if self._getPassive(vehicle, group) is None:
            return
        else:
            return getProvider(group).getLiveEvent(vehicle)

    def getPassiveViews(self, vehicle):
        return [ self._viewFrom(passive, vehicle) for passive in self._getPassives(vehicle) ]

    def getPassiveView(self, vehicle, group):
        passive = self._getPassive(vehicle, group)
        if passive:
            return self._viewFrom(passive, vehicle)
        else:
            return

    def getPassiveStatus(self, vehicle, group):
        passive = self._getPassive(vehicle, group)
        if passive:
            return self._statusFrom(passive, vehicle)
        else:
            return

    def _viewFrom(self, passive, vehicle):
        group = passive['group']
        provider = getProvider(group)
        params = passive.get('params', {})
        live = self._liveState(provider, vehicle)
        return {'group': group, 
           'icon': provider.ICON or '', 
           'roleIcon': self._resolveRoleIcon(vehicle), 
           'tooltip': self._buildTooltip(group, params, live), 
           'status': provider.getStatus(params, live), 
           'live': live}

    def _statusFrom(self, passive, vehicle):
        provider = getProvider(passive['group'])
        return provider.getStatus(passive.get('params', {}), self._liveState(provider, vehicle))

    def _liveState(self, provider, vehicle):
        if self._CONTEXT != RolePassiveContext.BATTLE:
            return {}
        return provider.getBattleLiveState(vehicle)

    def _buildTooltip(self, group, params, additionalContext=None):
        merged = dict(getProvider(group).getDisplayParams(params))
        if additionalContext:
            merged.update(additionalContext)
        formatted = {k:backport.getNiceNumberFormat(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else v for k, v in merged.items()}
        return {'group': group, 'context': self._CONTEXT, 'params': formatted}

    def _resolveRoleIcon(self, vehicle):
        roleTag = getPlayerVehicleRole(self._getVehicleType(vehicle))
        if roleTag:
            return self._getRoleIconId(roleTag)
        return ''

    def _getRoleIconId(self, roleTag):
        return roleTag

    def _getVehicleType(self, vehicle):
        raise NotImplementedError

    def _getGameParams(self):
        return self._lobbyContext.getServerSettings().getSettings().get(LAST_STAND_ROLE_PASSIVE_PARAMS_KEY, {})

    def _getPassives(self, vehicle):
        vehicleType = self._getVehicleType(vehicle)
        if vehicleType is None:
            return []
        else:
            roleTag = getPlayerVehicleRole(vehicleType)
            if not roleTag:
                return []
            return self._getGameParams().get('rolePassivesConfig', {}).get(roleTag, [])

    def _getPassive(self, vehicle, group):
        return next((passive for passive in self._getPassives(vehicle) if passive['group'] == group), None)