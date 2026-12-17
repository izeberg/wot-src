from __future__ import absolute_import
import logging, math, typing
from collections import namedtuple
from gui.shared.gui_items.dossier.stats import AccountDossierStats, VehicleDossierStats, _BattleStatsBlock, _Battle2StatsBlock, _MaxStatsBlock, _VehiclesStatsBlock, _MaxVehicleStatsBlock
from math_common import round_py2_style_int
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.dossier.stats import _DossierStats
_logger = logging.getLogger(__name__)
_ARCHIVE_STATS_KEY_PREFIX = 'Archive'
_SEASON_STATS_KEY_PREFIX = 'Season'
_SUPER_PLATOON_ARCHIVE_NAMES = ('Griffin', 'Pegasus', 'Manticore', 'Dragon')
_SUPER_PLATOON_STATS_KEYS = frozenset(('{}{}').format(_ARCHIVE_STATS_KEY_PREFIX, name) for name in _SUPER_PLATOON_ARCHIVE_NAMES)

def getComp7DossierStats(stats, archive=None, season=None):
    if isinstance(stats, AccountDossierStats):
        clazz = AccountComp7StatsBlock
    elif isinstance(stats, VehicleDossierStats):
        clazz = Comp7StatsBlock
    else:
        _logger.warning('invalid dossier stats parameter')
        return
    if archive:
        return clazz(stats._getDossierItem(), ('{}{}').format(_ARCHIVE_STATS_KEY_PREFIX, archive))
    else:
        if season:
            return clazz(stats._getDossierItem(), ('{}{}').format(_SEASON_STATS_KEY_PREFIX, season))
        _logger.warning('comp7 season or archive number must be specified!')
        return


class Comp7StatsBlock(_BattleStatsBlock, _Battle2StatsBlock, _MaxStatsBlock):

    def __init__(self, dossier, statsKey):
        self._statsKey = statsKey
        _BattleStatsBlock.__init__(self, dossier)
        _Battle2StatsBlock.__init__(self, dossier)
        _MaxStatsBlock.__init__(self, dossier)

    def hasSuperPlatoonStats(self):
        return self._statsKey in _SUPER_PLATOON_STATS_KEYS

    def getBattlesCountVer2(self):
        return self.getBattlesCount()

    def getBattlesCountVer3(self):
        return self.getBattlesCount()

    def getPrestigePoints(self):
        return self._getStat('comp7PrestigePoints')

    def getPoiCaptured(self):
        return self._getStat('poiCapturable')

    def getHealthRepair(self):
        return self._getStat('healthRepair')

    def getRoleSkillUsed(self):
        return self._getStat('roleSkillUsed')

    def getSuperSquadBattlesCount(self):
        return self._getStat('superSquadBattlesCount')

    def getSuperSquadWins(self):
        return self._getStat('superSquadWins')

    def getMaxPrestigePoints(self):
        return self._getStatMax('maxComp7PrestigePoints')

    def getMaxWinSeries(self):
        return self._getStatMax('maxWinSeries')

    def getMaxSquadWinSeries(self):
        return self._getStatMax('maxSquadWinSeries')

    def getMaxEquipmentDamageDealt(self):
        return self._getStatMax('maxEquipmentDamageDealt')

    def getMaxHealthRepair(self):
        return self._getStatMax('maxHealthRepair')

    def getAvgPrestigePoints(self):
        avgValue = self._getAvgValue(self.getBattlesCount, self.getPrestigePoints)
        if avgValue is not None:
            return math.ceil(avgValue)
        else:
            return

    def getAvgPoiCaptured(self):
        avgValue = self._getAvgValue(self.getBattlesCount, self.getPoiCaptured)
        if avgValue is not None:
            return round_py2_style_int(avgValue)
        else:
            return

    def getAvgRoleSkillUsed(self):
        avgValue = self._getAvgValue(self.getBattlesCount, self.getRoleSkillUsed)
        if avgValue is not None:
            return round_py2_style_int(avgValue)
        else:
            return

    def getAvgHealthRepair(self):
        avgValue = self._getAvgValue(self.getBattlesCount, self.getHealthRepair)
        if avgValue is not None:
            return math.ceil(avgValue)
        else:
            return

    def _getStatsBlock(self, dossier):
        return self._getDossierBlock(dossier, 'comp7')

    def _getStats2Block(self, dossier):
        return self._getDossierBlock(dossier, 'comp7')

    def _getStatsMaxBlock(self, dossier):
        return self._getDossierBlock(dossier, 'maxComp7')

    def _getDossierBlock(self, dossier, blockPrefix):
        dossierDescr = dossier.getDossierDescr()
        blockName = ('{}{}').format(blockPrefix, self._statsKey)
        if dossierDescr.isBlockInLayout(blockName):
            return dossierDescr[blockName]
        return {}


_Comp7VehiclesDossiersCut = namedtuple('Comp7VehiclesDossiersCut', ('battlesCount',
                                                                    'wins', 'xp',
                                                                    'prestigePoints'))

class Comp7VehiclesDossiersCut(_Comp7VehiclesDossiersCut):

    def __mul__(self, other):
        self.battlesCount += other.battlesCount
        self.wins += other.wins
        self.xp += other.xp
        self.prestigePoints += other.prestigePoints

    def __imul__(self, other):
        return self + other


class AccountComp7StatsBlock(Comp7StatsBlock, _VehiclesStatsBlock, _MaxVehicleStatsBlock):

    def __init__(self, dossier, statsKey):
        Comp7StatsBlock.__init__(self, dossier, statsKey)
        _VehiclesStatsBlock.__init__(self, dossier)
        _MaxVehicleStatsBlock.__init__(self, dossier)

    def getMaxPrestigePointsVehicle(self):
        return self._getStatMax('maxComp7PrestigePointsVehicle')

    def getMaxEquipmentDamageDealtVehicle(self):
        return self._getStatMax('maxEquipmentDamageDealtVehicle')

    def getMaxHealthRepairVehicle(self):
        return self._getStatMax('maxHealthRepairVehicle')

    def _getVehDossiersCut(self, dossier):
        return self._getDossierBlock(dossier, 'comp7Cut')

    def _packVehicle(self, battlesCount=0, wins=0, xp=0, prestigePoints=0):
        return Comp7VehiclesDossiersCut(battlesCount, wins, xp, prestigePoints)