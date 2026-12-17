from __future__ import absolute_import
from builtins import round
from future.utils import viewvalues
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand_common.last_stand_constants import BOOSTER_FACTOR_NAMES, BOOSTER_FACTOR_OPERATIONS
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, Optional
    from Event import Event

class RolePassiveState(object):
    UNKNOWN = 'unknown'
    ACTIVE = 'active'
    INACTIVE = 'inactive'


class RolePassiveViewProvider(object):
    GROUP = None
    ICON = None

    def getBattleLiveState(self, vehicle):
        return {}

    def getStatus(self, params, live):
        return RolePassiveState.UNKNOWN

    def getDisplayParams(self, params):
        display = {key:value for key, value in params.items() if key != 'effects' if key != 'effects'}
        for effect in params.get('effects') or ():
            display.update(effect)

        return display

    def getLiveEvent(self, vehicle):
        comp = self._findGroupComponent(vehicle, self.GROUP, 'onStatusChanged')
        if comp is not None:
            return comp.onStatusChanged
        else:
            return

    @staticmethod
    def _findGroupComponent(vehicle, groupName, attrName):
        components = getattr(vehicle, 'dynamicComponents', None)
        if not components:
            return
        else:
            for keyName, comp in components.items():
                if keyName.split('__')[0] == groupName and hasattr(comp, attrName):
                    return comp

            return


class LSFatalBlockViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_fatal_block'
    ICON = 'LS_passive_fatal_block'

    def getBattleLiveState(self, vehicle):
        comp = self._findGroupComponent(vehicle, self.GROUP, 'blocksLeft')
        if comp is not None:
            return {'blocksLeft': comp.blocksLeft}
        else:
            return {}

    def getStatus(self, params, live):
        if 'blocksLeft' not in live:
            return RolePassiveState.UNKNOWN
        if live['blocksLeft'] > 0:
            return RolePassiveState.ACTIVE
        return RolePassiveState.INACTIVE


class LSMiriumPowerViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_mirium_power'
    ICON = 'LS_passive_mirium_power'

    def getBattleLiveState(self, vehicle):
        comp = self._soulsContainer(vehicle)
        if comp is not None:
            return {'souls': comp.souls}
        else:
            return {}

    def getStatus(self, params, live):
        if 'souls' not in live:
            return RolePassiveState.UNKNOWN
        portion = max(int(params.get('miriumPortion', 1)), 1)
        if live['souls'] >= portion:
            return RolePassiveState.ACTIVE
        return RolePassiveState.INACTIVE

    def getDisplayParams(self, params):
        return {'damageFactor': round(params.get('damageFactor', 0.0) * 100, 2), 'miriumPortion': max(int(params.get('miriumPortion', 1)), 1)}

    def getLiveEvent(self, vehicle):
        comp = self._soulsContainer(vehicle)
        if comp is not None:
            return comp.onChangeSoulsCount
        else:
            return

    @staticmethod
    def _soulsContainer(vehicle):
        return getattr(vehicle, 'lsSoulsContainer', None)


class LSMiriumRewardViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_mirium_reward'
    ICON = 'LS_passive_mirium_reward'

    def getStatus(self, params, live):
        return RolePassiveState.ACTIVE

    def getDisplayParams(self, params):
        factor = (params.get('factors') or {}).get(BOOSTER_FACTOR_NAMES.RECEIVE_SOULS_AFTER_WAVE) or {}
        return {'miriumGain': factor.get(BOOSTER_FACTOR_OPERATIONS.ADD, 0)}


class LSReloadBoostViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_reload_boost'
    ICON = 'LS_passive_reload_boost'

    def getStatus(self, params, live):
        return RolePassiveState.ACTIVE


class LSPrecisionRewardViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_precision_reward'
    ICON = 'LS_passive_precision_reward'

    def getBattleLiveState(self, vehicle):
        comp = self._findGroupComponent(vehicle, self.GROUP, 'isCharged')
        if comp is not None:
            return {'isCharged': comp.isCharged}
        else:
            return {}

    def getStatus(self, params, live):
        if 'isCharged' not in live:
            return RolePassiveState.UNKNOWN
        if live['isCharged']:
            return RolePassiveState.ACTIVE
        return RolePassiveState.INACTIVE

    def getDisplayParams(self, params):
        return {'miriumPerDamage': round(params.get('miriumPerDamage', 0.0) * 100, 2), 'miriumPerHit': int(round(params.get('miriumPerHit', 0.0)))}


class LSAgilityBoostViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_agility_boost'
    ICON = 'LS_passive_agility_boost'

    def getBattleLiveState(self, vehicle):
        comp = self._findGroupComponent(vehicle, self.GROUP, 'isBoosting')
        if comp is not None:
            return {'isBoosting': bool(comp.isBoosting)}
        else:
            return {}

    def getStatus(self, params, live):
        if 'isBoosting' not in live:
            return RolePassiveState.UNKNOWN
        if live['isBoosting']:
            return RolePassiveState.ACTIVE
        return RolePassiveState.INACTIVE


class LSReflectiveArmorViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_reflective_armor'
    ICON = 'LS_passive_reflective_armor'

    def getStatus(self, params, live):
        return RolePassiveState.ACTIVE


class LSObeliskDamageTransferViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_obelisk_damage_transfer'
    ICON = 'LS_passive_obelisk_damage_transfer'

    def getStatus(self, params, live):
        return RolePassiveState.ACTIVE

    def getDisplayParams(self, params):
        factor = (params.get('factors') or {}).get(BOOSTER_FACTOR_NAMES.OBELISK_TRANSLATED_DAMAGE) or {}
        return {'percent': int(round(factor.get(BOOSTER_FACTOR_OPERATIONS.ADD_PERCENT, 0.0) * 100)), 
           'add': factor.get(BOOSTER_FACTOR_OPERATIONS.ADD, 0.0)}


class LSSupportRepairViewProvider(RolePassiveViewProvider):
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)
    GROUP = 'LS_passive_support_repair'
    ICON = 'LS_passive_support_repair'

    def getStatus(self, params, live):
        ctrl = self._sessionProvider.shared.equipments
        if not ctrl:
            return RolePassiveState.UNKNOWN
        hasLSEquipment = any('LS_equipment' in item.getTags() and 'LS_emptySlot' not in item.getTags() for item in viewvalues(ctrl.getEquipments()))
        if hasLSEquipment:
            return RolePassiveState.ACTIVE
        return RolePassiveState.INACTIVE


class LSMiriumConversionViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_mirium_conversion'
    ICON = 'LS_passive_mirium_conversion'

    def getStatus(self, params, live):
        return RolePassiveState.ACTIVE


class LSLongRangeDamageViewProvider(RolePassiveViewProvider):
    GROUP = 'LS_passive_long_range_damage'
    ICON = 'LS_passive_long_range_damage'

    def getStatus(self, params, live):
        return RolePassiveState.ACTIVE

    def getDisplayParams(self, params):
        return {'minDistance': int(round(params.get('minDistance', 0.0))), 
           'maxDistance': int(round(params.get('maxDistance', 0.0))), 
           'minDamageFactor': int(round(params.get('minDamageFactor', 0.0) * 100)), 
           'maxDamageFactor': int(round(params.get('maxDamageFactor', 0.0) * 100))}


class LSMiriumRegenerationViewProvider(RolePassiveViewProvider):
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)
    GROUP = 'LS_passive_mirium_regeneration'
    ICON = 'LS_passive_mirium_regeneration'

    def getStatus(self, params, live):
        ctrl = self._sessionProvider.shared.equipments
        if not ctrl:
            return RolePassiveState.UNKNOWN
        hasLSEquipment = any('LS_equipment' in item.getTags() and 'LS_emptySlot' not in item.getTags() for item in viewvalues(ctrl.getEquipments()))
        if hasLSEquipment:
            return RolePassiveState.ACTIVE
        return RolePassiveState.INACTIVE

    def getLiveEvent(self, vehicle):
        comp = self._soulsContainer(vehicle)
        if comp is not None:
            return comp.onChangeSoulsCount
        else:
            return

    @staticmethod
    def _soulsContainer(vehicle):
        return getattr(vehicle, 'lsSoulsContainer', None)


ROLE_PASSIVE_PROVIDERS = {provider.GROUP:provider for provider in (
 LSFatalBlockViewProvider(),
 LSMiriumPowerViewProvider(),
 LSMiriumRewardViewProvider(),
 LSReloadBoostViewProvider(),
 LSPrecisionRewardViewProvider(),
 LSAgilityBoostViewProvider(),
 LSReflectiveArmorViewProvider(),
 LSObeliskDamageTransferViewProvider(),
 LSSupportRepairViewProvider(),
 LSMiriumConversionViewProvider(),
 LSLongRangeDamageViewProvider(),
 LSMiriumRegenerationViewProvider())}
_DEFAULT_PROVIDER = RolePassiveViewProvider()

def getProvider(group):
    return ROLE_PASSIVE_PROVIDERS.get(group, _DEFAULT_PROVIDER)