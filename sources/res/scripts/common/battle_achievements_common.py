from __future__ import absolute_import
from future.utils import viewitems
import nations
from dossiers2.custom.records import RECORD_DB_IDS
DISABLE_ACHIEVEMENTS_VEHICLE_TAG = 'disableIBA'
EXCLUDED_VEHICLE_TAGS = ('observer', DISABLE_ACHIEVEMENTS_VEHICLE_TAG)
COMPONENTS_DATA_KEY = 'battleAchievements'
REGULAR_MEDAL_CLASS = 0

class SnapshotSection(object):
    STATS = 'stats'
    MEDAL_CLASSES = 'medalClasses'
    KILL_COUNTERS = 'killCounters'
    TANK_EXPERT = 'tankExpert'
    SERIES = 'series'


class BattleMedalPriority(object):
    HIGH = 1
    LOW = 2


STAGE_MEDAL_STATS = {'medalCarius': 'frags', 
   'medalEkins': 'frags8p', 
   'medalKnispel': 'damage', 
   'medalPoppel': 'spotted', 
   'medalLavrinenko': 'droppedCapturePoints'}
KILL_COUNTER_MEDALS = {'beasthunter': 'fragsBeast', 
   'sinai': 'fragsSinai', 
   'pattonValley': 'fragsPatton', 
   'mousebane': 'mousebane'}
SERIES_MEDALS = {'handOfDeath': 'killing', 
   'titleSniper': 'sniper', 
   'armorPiercer': 'piercing'}
TANK_EXPERT_MEDAL = 'tankExpert'

def getNationTankExpertMedal(nationID):
    return ('{}{}').format(TANK_EXPERT_MEDAL, nationID)


def _getRecordBlock(name):
    if name in SERIES_MEDALS:
        return 'singleAchievements'
    return 'achievements'


NATION_TANK_EXPERT_MEDALS = tuple(getNationTankExpertMedal(nationID) for nationID in range(len(nations.NAMES)) if (
 'achievements', getNationTankExpertMedal(nationID)) in RECORD_DB_IDS)
_MEDAL_PRIORITIES = {'heroesOfRassenay': BattleMedalPriority.HIGH, 
   'medalNikolas': BattleMedalPriority.HIGH, 
   'medalBurda': BattleMedalPriority.HIGH, 
   'medalFadin': BattleMedalPriority.HIGH, 
   'medalLafayettePool': BattleMedalPriority.HIGH, 
   'medalDeLanglade': BattleMedalPriority.HIGH, 
   'medalOskin': BattleMedalPriority.HIGH, 
   'medalHalonen': BattleMedalPriority.HIGH, 
   'huntsman': BattleMedalPriority.HIGH, 
   'medalOrlik': BattleMedalPriority.HIGH, 
   'medalRadleyWalters': BattleMedalPriority.HIGH, 
   'medalLehvaslaiho': BattleMedalPriority.HIGH, 
   'medalPascucci': BattleMedalPriority.HIGH, 
   'medalCarius': BattleMedalPriority.HIGH, 
   'medalEkins': BattleMedalPriority.HIGH, 
   'medalKnispel': BattleMedalPriority.HIGH, 
   'medalPoppel': BattleMedalPriority.HIGH, 
   'medalLavrinenko': BattleMedalPriority.HIGH, 
   'defender': BattleMedalPriority.HIGH, 
   'medalCrucialContribution': BattleMedalPriority.HIGH, 
   'medalMonolith': BattleMedalPriority.LOW, 
   'luckyDevil': BattleMedalPriority.LOW, 
   'even': BattleMedalPriority.LOW, 
   'demolition': BattleMedalPriority.LOW, 
   'arsonist': BattleMedalPriority.LOW, 
   'ironMan': BattleMedalPriority.LOW, 
   'bonecrusher': BattleMedalPriority.LOW, 
   TANK_EXPERT_MEDAL: BattleMedalPriority.LOW, 
   'medalCoolBlood': BattleMedalPriority.LOW, 
   'medalAntiSpgFire': BattleMedalPriority.LOW, 
   'pattonValley': BattleMedalPriority.LOW, 
   'bombardier': BattleMedalPriority.LOW, 
   'mousebane': BattleMedalPriority.LOW, 
   'beasthunter': BattleMedalPriority.LOW, 
   'sinai': BattleMedalPriority.LOW, 
   'kamikaze': BattleMedalPriority.LOW, 
   'handOfDeath': BattleMedalPriority.LOW, 
   'armorPiercer': BattleMedalPriority.LOW, 
   'titleSniper': BattleMedalPriority.LOW, 
   'duelist': BattleMedalPriority.LOW, 
   'shootToKill': BattleMedalPriority.LOW}
_MEDAL_PRIORITIES.update({name:BattleMedalPriority.LOW for name in NATION_TANK_EXPERT_MEDALS})
BATTLE_MEDAL_IDS = {name:RECORD_DB_IDS[(_getRecordBlock(name), name)] for name in _MEDAL_PRIORITIES}
BATTLE_MEDAL_NAMES = {medalID:name for name, medalID in viewitems(BATTLE_MEDAL_IDS)}
_BATTLE_MEDAL_PRIORITIES = {BATTLE_MEDAL_IDS[name]:priority for name, priority in viewitems(_MEDAL_PRIORITIES)}

def getBattleMedalName(achievementID):
    return BATTLE_MEDAL_NAMES[achievementID]


def getBattleMedalPriority(achievementID):
    return _BATTLE_MEDAL_PRIORITIES.get(achievementID, BattleMedalPriority.LOW)