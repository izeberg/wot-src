from __future__ import absolute_import
from enum import Enum
from gui.impl.gen.resources import R
CONDITION_TEXT_RES = R.strings.challenges.condition
DEFAULT_CONDITION_TEXT_RES = R.strings.challenges.condition.unknown
DEFAULT_CONDITION_TITLE_TEXT_RES = R.strings.challenges.condition.unknown.title
ACHIEVEMENT_TEXT_RES = R.strings.achievements
MODIFIER_CONDITION_TEXT_RES = R.strings.challenges.condition.modifier
CHALLENGES_MODIFIER_CONDITIONS = ('isAlive', )
MARK_OF_MASTERY_RESULT_KEY = 'markOfMastery'

class TextResKey(str, Enum):
    EVENT_COUNT = 'eventCount'
    MIN_DISTANCE = 'minDistance'
    MAX_DISTANCE = 'maxDistance'
    TITLE = 'title'
    LIMITED_TIME = 'limittedTime'
    WHILE_ENEMY_INVISIBLE = 'whileEnemyInvisible'
    WHILE_INVISIBLE = 'whileInvisible'
    WHILE_FULL_HEALTH = 'whileFullHealth'
    RAMMING = 'ramming'
    TOTAL = 'total'
    WITHIN_VIEW_RANGE = 'withinViewRange'
    COMPARE_WITH_MAX_HEALTH = 'compareWithMaxHealth'
    CLASSES_DIVERSITY = 'classesDiversity'
    CLASSES = 'classes'
    WHILE_MOVING_AT_SPEED = 'whileMovingAtSpeed'
    ENEMY_IMMOBILIZED = 'enemyImmobilized'
    WHILE_STILL = 'whileStill'


class TemplateParam(str, Enum):
    GOAL = 'goal'
    DISTANCE = 'distance'
    TIME_LIMIT = 'timeLimit'
    CLASS_COUNT = 'classCount'
    VEHICLE_CLASS = 'vehicleClass'
    RANK = 'rank'
    ACHIEVEMENT = 'achievement'
    CONDITION = 'condition'
    SPEED = 'speed'
    MASTERY_CLASS = 'masteryClass'


class ConditionIcon(str, Enum):
    DEFAULT = 'folder'
    COMPLEX = 'folder'
    DAMAGE_BLOCK = 'damage_block'
    TOP = 'top'
    KILL_VEHICLES = 'kill_vehicles'
    DISCOVER = 'discover'
    HURT_VEHICLES = 'hurt_vehicles'
    RAM = 'ram'
    HIT = 'hit'
    ACHIEVEMENT = 'achievement'
    MODULE_CRIT = 'module_crit'
    EXPERIENCE = 'experience'
    ASSIST = 'assist'
    MASTER = 'master'


CHALLENGES_BATTLE_RESULT_ICONS = {'damageBlockedByArmor': ConditionIcon.DAMAGE_BLOCK, 
   'damageDealt': ConditionIcon.HURT_VEHICLES, 
   'kills': ConditionIcon.KILL_VEHICLES, 
   'spotted': ConditionIcon.DISCOVER, 
   'critsCount': ConditionIcon.MODULE_CRIT, 
   'spottedBeforeWeBecameSpotted': ConditionIcon.DISCOVER, 
   'percentFromTotalTeamDamage': ConditionIcon.HURT_VEHICLES, 
   'piercingEnemyHits': ConditionIcon.HIT, 
   'originalXP': ConditionIcon.EXPERIENCE, 
   MARK_OF_MASTERY_RESULT_KEY: ConditionIcon.MASTER}
CHALLENGES_AGGREGATED_KEY_PREFIXES = ('damageAssisted', 'killsAssisted')
CHALLENGES_AGGREGATED_RESULT_ICONS = {('killsAssistedRadioTrack', ): ConditionIcon.ASSIST}