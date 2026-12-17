from __future__ import absolute_import
import typing, BigWorld, CGF, ResMgr
from dyn_objects_cache import DynObjectsBase, _SpawnPointsConfig
from helpers import dependency
from items.vehicles import CAMOUFLAGE_KINDS
from skeletons.gui.battle_session import IBattleSessionProvider
from skeletons.dynamic_objects_cache import IBattleDynamicObjectsCache

class LSPrefabs(object):
    BEAM_IDLE = 'lsBeamIdle'
    BEAM_IDLE_WINTER = 'lsBeamIdleWinter'
    BEAM_DAMAGE = 'lsBeamDamage'
    BEAM_DAMAGE_WINTER = 'lsBeamDamageWinter'
    BEAM_DAMAGE_ENHANCED = 'lsBeamDamageEnhanced'
    BEAM_DAMAGE_ENHANCED_WINTER = 'lsBeamDamageEnhancedWinter'
    BEAM_REFLECTIVE_ARMOR = 'lsBeamReflectiveArmor'
    AOE_DAMAGE = 'lsAoeDamage'
    AOE_DRAIN_HP = 'lsAoeDrainHp'
    AOE_STUN = 'lsAoeStun'
    ALL = (
     BEAM_IDLE, BEAM_IDLE_WINTER, BEAM_DAMAGE, BEAM_DAMAGE_WINTER, BEAM_DAMAGE_ENHANCED,
     BEAM_DAMAGE_ENHANCED_WINTER, BEAM_REFLECTIVE_ARMOR, AOE_DAMAGE, AOE_DRAIN_HP, AOE_STUN)


class LSEffects(object):
    PHASE_SWITCH = 'lsPhaseSwitch'
    ALL = (
     PHASE_SWITCH,)


_SEASONAL_PREFAB_KEY = {CAMOUFLAGE_KINDS['winter']: {LSPrefabs.BEAM_IDLE: LSPrefabs.BEAM_IDLE_WINTER, 
                                LSPrefabs.BEAM_DAMAGE: LSPrefabs.BEAM_DAMAGE_WINTER, 
                                LSPrefabs.BEAM_DAMAGE_ENHANCED: LSPrefabs.BEAM_DAMAGE_ENHANCED_WINTER}}

@dependency.replace_none_kwargs(dynamicObjectsCache=IBattleDynamicObjectsCache, battleSession=IBattleSessionProvider)
def getPrefabPath(objID, dynamicObjectsCache=None, battleSession=None):
    return dynamicObjectsCache.getConfig(battleSession.arenaVisitor.getArenaGuiType()).getPrefab(objID)


@dependency.replace_none_kwargs(dynamicObjectsCache=IBattleDynamicObjectsCache, battleSession=IBattleSessionProvider)
def getSeasonalPrefabPath(objID, dynamicObjectsCache=None, battleSession=None):
    return dynamicObjectsCache.getConfig(battleSession.arenaVisitor.getArenaGuiType()).getSeasonalPrefab(objID)


@dependency.replace_none_kwargs(dynamicObjectsCache=IBattleDynamicObjectsCache, battleSession=IBattleSessionProvider)
def getEffectSection(objID, dynamicObjectsCache=None, battleSession=None):
    return dynamicObjectsCache.getConfig(battleSession.arenaVisitor.getArenaGuiType()).getEffectSection(objID)


class _LSDynObjects(DynObjectsBase):

    def __init__(self):
        super(_LSDynObjects, self).__init__()
        self.__prefabPaths = {}
        self.__effectSections = {}
        self.__spawnPointConfig = None
        self.__camouflageKind = None
        return

    def init(self, dataSection):
        if self._initialized:
            return
        for prefabKey in LSPrefabs.ALL:
            self.__prefabPaths[prefabKey] = self.__readPrefab(dataSection, prefabKey)

        for effectKey in LSEffects.ALL:
            self.__effectSections[effectKey] = self.__readEffect(dataSection, effectKey)

        if self.__prefabPaths:
            CGF.cachePrefabs(list(self.__prefabPaths.values()))
        self.__spawnPointConfig = _SpawnPointsConfig.createFromXML(dataSection['lsSpawnPointsConfig'])
        super(_LSDynObjects, self).init(dataSection)

    def clear(self):
        if self.__prefabPaths:
            CGF.removePrefabsFromCache(list(self.__prefabPaths.values()))
            self.__prefabPaths.clear()
        self.__camouflageKind = None
        self._initialized = False
        super(_LSDynObjects, self).clear()
        return

    def destroy(self):
        self.clear()
        self.__effectSections.clear()
        self.__spawnPointConfig = None
        super(_LSDynObjects, self).destroy()
        return

    def getPrefab(self, key):
        return self.__prefabPaths.get(key, None)

    def getSeasonalPrefab(self, key):
        seasonalKeys = _SEASONAL_PREFAB_KEY.get(self.__getCamouflageKind())
        if seasonalKeys is not None:
            prefabPath = self.getPrefab(seasonalKeys.get(key))
            if prefabPath:
                return prefabPath
        return self.getPrefab(key)

    def getEffectSection(self, key):
        return self.__effectSections.get(key, None)

    def getSpawnPointsConfig(self):
        return self.__spawnPointConfig

    def __getCamouflageKind(self):
        if self.__camouflageKind is None:
            arenaType = getattr(getattr(BigWorld.player(), 'arena', None), 'arenaType', None)
            if arenaType is not None:
                self.__camouflageKind = arenaType.vehicleCamouflageKind
        return self.__camouflageKind

    @staticmethod
    def __readPrefab(dataSection, key):
        return dataSection[key].readString('prefab')

    @staticmethod
    def __readEffect(dataSection, key):
        return ResMgr.openSection(dataSection[key].readString('effect'))