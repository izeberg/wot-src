from __future__ import absolute_import, division
import typing, logging
from constants import ATTACK_REASON
from dossiers2.custom.records import DB_ID_TO_RECORD
from gui.Scaleform.genConsts.MISSIONS_ALIASES import MISSIONS_ALIASES
from gui.impl import backport
from gui.server_events.cond_formatters import TOP_RANGE_LOWEST
from gui.server_events.cond_formatters.challenges.constants import CHALLENGES_BATTLE_RESULT_ICONS, CONDITION_TEXT_RES, DEFAULT_CONDITION_TITLE_TEXT_RES, DEFAULT_CONDITION_TEXT_RES, ACHIEVEMENT_TEXT_RES, MODIFIER_CONDITION_TEXT_RES, ConditionIcon, TextResKey, TemplateParam, CHALLENGES_AGGREGATED_KEY_PREFIXES, CHALLENGES_AGGREGATED_RESULT_ICONS, MARK_OF_MASTERY_RESULT_KEY
from gui.server_events.cond_formatters.challenges.helpers import packDescriptionField, packTitleField, getRelationValue, getText, getPluralNumber
from gui.server_events.cond_formatters.formatters import SimpleMissionsFormatter, MissionsBattleConditionsFormatter
from gui.server_events.formatters import packMissionIconCondition, RELATIONS
from gui.shared.utils.functions import replaceHyphenToUnderscore
from shared_utils import first
from helpers import time_utils
if typing.TYPE_CHECKING:
    from typing import Any, Dict, List, Optional, Tuple
    from gui.server_events.conditions import _Condition, _VehsListCondition, BattleResults, Achievements
    from gui.server_events.cond_formatters import FormattableField
    from gui.server_events.event_items import ServerEventAbstract
    from gui.server_events.formatters import PreFormattedCondition
    from frameworks.wulf import PyResAccessor
_logger = logging.getLogger(__name__)

class ChallengePostBattleConditionsFormatter(MissionsBattleConditionsFormatter):

    def __init__(self):
        super(ChallengePostBattleConditionsFormatter, self).__init__({'vehicleKills': ChallengeVehicleKillsFormatter(), 
           'vehicleDamage': ChallengeVehicleDamageFormatter(), 
           'achievements': ChallengeAchievementsFormatter(), 
           'results': ChallengeBattleResultsFormatter(), 
           'vehicleStun': ChallengeDefaultFormatter(), 
           'win': ChallengeDefaultFormatter(), 
           'isAlive': ChallengeDefaultFormatter(), 
           'clanKills': ChallengeDefaultFormatter(), 
           'unitResults': ChallengeDefaultFormatter(), 
           'crits': ChallengeDefaultFormatter(), 
           'multiStunEvent': ChallengeDefaultFormatter(), 
           'firstBlood': ChallengeDefaultFormatter(), 
           'vehicleBlockedByArmor': ChallengeVehicleBlockedByArmorFormatter()})


class ChallengeDefaultFormatter(SimpleMissionsFormatter):

    def format(self, condition, event, modifierCondition=None):
        return self._format(condition, event, modifierCondition)

    def getDescription(self, condition, modifierCondition=None):
        return self._getDescription(condition, modifierCondition)

    @classmethod
    def _getTitle(cls, condition):
        return packTitleField(DEFAULT_CONDITION_TITLE_TEXT_RES)

    def _getDescription(self, condition, modifierCondition=None):
        textRes, textParams = self._getDescriptionData(condition)
        pluralNumber = self._getPluralNumber(condition)
        if modifierCondition is None or not textRes.exists() or textRes() == DEFAULT_CONDITION_TEXT_RES():
            return packDescriptionField(textRes, pluralNumber, **textParams)
        else:
            description = getText(textRes(), pluralNumber, **textParams)
            return packDescriptionField(MODIFIER_CONDITION_TEXT_RES.dyn(modifierCondition.getName()), **{TemplateParam.CONDITION: description})

    def _getDescriptionData(self, condition):
        return (
         DEFAULT_CONDITION_TEXT_RES, {})

    def _getPluralNumber(self, condition):
        return

    @staticmethod
    def _getRelationTextRes(textRes, condition):
        relation = first(r for r in RELATIONS.ALL() if r in condition.getData())
        if relation is None or relation == RELATIONS.GTQ:
            return textRes
        return textRes.dyn(relation)

    @classmethod
    def _getIconKey(cls, condition=None):
        return ConditionIcon.DEFAULT

    def _format(self, condition, event, modifierCondition=None):
        if event.isGuiDisabled():
            return []
        return [self._packGui(condition, modifierCondition)]

    def _packGui(self, condition, modifierCondition=None):
        return packMissionIconCondition(self.getTitle(condition), MISSIONS_ALIASES.NONE, self.getDescription(condition, modifierCondition), self._getIconKey(condition), sortKey=self._getSortKey(condition), progressID=condition.progressID)


class ChallengeVehicleListFormatter(ChallengeDefaultFormatter):

    @classmethod
    def _getLabelRes(cls, condition):
        raise NotImplementedError

    def _getDescriptionData(self, condition):
        attackReason = condition.getAttackReason()
        distance = condition.getDistance()
        timeLimit = condition.getTimeLimit()
        whileMovingAtSpeed = condition.getWhileMovingAtSpeed()
        vehClasses = condition.parseClasses(condition.data)
        classesDiversity = condition.getClassesDiversity()
        textRes = self._getLabelRes(condition)
        textParams = {TemplateParam.GOAL: getRelationValue(condition)}
        if attackReason == ATTACK_REASON.RAM:
            textRes = textRes.dyn(attackReason)
        if distance is not None:
            if distance == 0:
                textRes = textRes.dyn(TextResKey.WITHIN_VIEW_RANGE)
            elif distance > 0:
                textRes = textRes.dyn(TextResKey.MIN_DISTANCE)
                textParams[TemplateParam.DISTANCE] = backport.getIntegralFormat(distance)
            else:
                textRes = textRes.dyn(TextResKey.MAX_DISTANCE)
                textParams[TemplateParam.DISTANCE] = backport.getIntegralFormat(-distance)
        if timeLimit is not None:
            textRes = textRes.dyn(TextResKey.LIMITED_TIME)
            textParams[TemplateParam.TIME_LIMIT] = backport.getNiceNumberFormat(timeLimit / time_utils.ONE_MINUTE)
        if condition.getwhileEnemyInvisible():
            textRes = textRes.dyn(TextResKey.WHILE_ENEMY_INVISIBLE)
        if condition.getWhileInvisible():
            textRes = textRes.dyn(TextResKey.WHILE_INVISIBLE)
        if condition.getWhileFullHealth():
            textRes = textRes.dyn(TextResKey.WHILE_FULL_HEALTH)
        if whileMovingAtSpeed:
            textRes = textRes.dyn(TextResKey.WHILE_MOVING_AT_SPEED)
            textParams[TemplateParam.SPEED] = backport.getIntegralFormat(whileMovingAtSpeed)
        if condition.getEnemyImmobilized():
            textRes = textRes.dyn(TextResKey.ENEMY_IMMOBILIZED)
        if condition.getWhileStill():
            textRes = textRes.dyn(TextResKey.WHILE_STILL)
        if vehClasses:
            if len(vehClasses) > 1:
                _logger.error('More than 1 class in condition: %s', condition.data)
            vehClass = replaceHyphenToUnderscore(first(vehClasses))
            textRes = textRes.dyn(TextResKey.CLASSES)
            textParams[TemplateParam.VEHICLE_CLASS] = getText(CONDITION_TEXT_RES.classes.dyn(vehClass)(), self._getClassPluralNumber(condition))
        if classesDiversity is not None:
            textRes = textRes.dyn(TextResKey.CLASSES_DIVERSITY)
            textParams[TemplateParam.CLASS_COUNT] = backport.getIntegralFormat(classesDiversity)
        return (self._getRelationTextRes(textRes, condition), textParams)

    def _getPluralNumber(self, condition):
        return getPluralNumber(condition)

    def _getClassPluralNumber(self, condition):
        return


class ChallengeVehicleDamageFormatter(ChallengeVehicleListFormatter):

    @classmethod
    def _getLabelRes(cls, condition):
        textRes = CONDITION_TEXT_RES.damageDealt
        if condition.isEventCount():
            textRes = textRes.dyn(TextResKey.EVENT_COUNT)
        return textRes

    @classmethod
    def _getIconKey(cls, condition=None):
        if condition.getAttackReason() == ATTACK_REASON.RAM:
            return ConditionIcon.RAM
        return ConditionIcon.HURT_VEHICLES

    @classmethod
    def _getTitle(cls, condition):
        textRes = CONDITION_TEXT_RES.damageDealt
        if condition.getAttackReason() == ATTACK_REASON.RAM:
            textRes = textRes.dyn(TextResKey.RAMMING)
        return packTitleField(textRes.dyn(TextResKey.TITLE))


class ChallengeVehicleKillsFormatter(ChallengeVehicleListFormatter):

    @classmethod
    def _getLabelRes(cls, condition):
        return CONDITION_TEXT_RES.kills

    def _getClassPluralNumber(self, condition):
        return self._getPluralNumber(condition)

    @classmethod
    def _getIconKey(cls, condition=None):
        return ConditionIcon.KILL_VEHICLES

    @classmethod
    def _getTitle(cls, condition):
        return packTitleField(CONDITION_TEXT_RES.kills.title)


class ChallengeVehicleBlockedByArmorFormatter(ChallengeVehicleListFormatter):

    @classmethod
    def _getLabelRes(cls, condition):
        return CONDITION_TEXT_RES.damageBlockedByArmor

    @classmethod
    def _getIconKey(cls, condition=None):
        return ConditionIcon.DAMAGE_BLOCK

    @classmethod
    def _getTitle(cls, condition):
        return packTitleField(CONDITION_TEXT_RES.damageBlockedByArmor.title)


class ChallengeBattleResultsFormatter(ChallengeDefaultFormatter):

    @classmethod
    def _getTitle(cls, condition):
        keyName = condition.keyName
        _, topRangeLower = condition.getMaxRange()
        if topRangeLower < TOP_RANGE_LOWEST:
            return packTitleField(CONDITION_TEXT_RES.top.title)
        else:
            if keyName is not None:
                return packTitleField(CONDITION_TEXT_RES.dyn(keyName).dyn(TextResKey.TITLE))
            aggregatedKeys = condition.getAggregatedKeys()
            if aggregatedKeys:
                titleRes = cls._getAggregatedTextRes(aggregatedKeys).dyn(TextResKey.TITLE)
                return packTitleField(titleRes if titleRes.exists() else CONDITION_TEXT_RES.aggregated.title)
            return super(ChallengeBattleResultsFormatter, cls)._getTitle(condition)

    def _getDescriptionData(self, condition):
        keyName = condition.keyName
        aggregatedKeys = condition.getAggregatedKeys()
        _, topRangeLower = condition.getMaxRange()
        if keyName is not None:
            if topRangeLower < TOP_RANGE_LOWEST:
                textRes = CONDITION_TEXT_RES.top.dyn(keyName)
                if condition.isTotal():
                    textRes = textRes.dyn(TextResKey.TOTAL)
                return (
                 textRes, {TemplateParam.RANK: topRangeLower})
            else:
                textRes = CONDITION_TEXT_RES.dyn(keyName)
                if condition.compareWithMaxHealth:
                    textRes = textRes.dyn(TextResKey.COMPARE_WITH_MAX_HEALTH)
                textRes = self._getRelationTextRes(textRes, condition)
                textParams = {TemplateParam.GOAL: getRelationValue(condition)}
                if keyName == MARK_OF_MASTERY_RESULT_KEY and condition.relationValue is not None:
                    nameRes = ACHIEVEMENT_TEXT_RES.achievement.dyn('master%d' % condition.relationValue)
                    if not nameRes.exists():
                        _logger.error('Unsupported mark of mastery in condition: %s', condition.getData())
                        return super(ChallengeBattleResultsFormatter, self)._getDescriptionData(condition)
                    textParams[TemplateParam.MASTERY_CLASS] = backport.text(nameRes())
                return (textRes, textParams)

        elif aggregatedKeys:
            textRes = self._getAggregatedTextRes(aggregatedKeys)
            if condition.compareWithMaxHealth:
                textRes = textRes.dyn(TextResKey.COMPARE_WITH_MAX_HEALTH)
            textRes = self._getRelationTextRes(textRes, condition)
            return (
             textRes, {TemplateParam.GOAL: getRelationValue(condition)})
        return super(ChallengeBattleResultsFormatter, self)._getDescriptionData(condition)

    def _getPluralNumber(self, condition):
        _, topRangeLower = condition.getMaxRange()
        if topRangeLower < TOP_RANGE_LOWEST:
            return None
        else:
            return getPluralNumber(condition)

    @classmethod
    def _getIconKey(cls, condition=None):
        keyName = condition.keyName
        _, topRangeLower = condition.getMaxRange()
        if topRangeLower < TOP_RANGE_LOWEST:
            return ConditionIcon.TOP
        else:
            aggregatedKeys = condition.getAggregatedKeys()
            if aggregatedKeys:
                processedKeys = tuple(cls._processAggregatedKeys(aggregatedKeys))
                return CHALLENGES_AGGREGATED_RESULT_ICONS.get(processedKeys, ConditionIcon.COMPLEX)
            if keyName is not None:
                iconKey = CHALLENGES_BATTLE_RESULT_ICONS.get(keyName)
                if iconKey is not None:
                    return iconKey
            return super(ChallengeBattleResultsFormatter, cls)._getIconKey(condition)

    @classmethod
    def _getAggregatedTextRes(cls, aggregatedKeys):
        textRes = CONDITION_TEXT_RES.aggregated
        for key in cls._processAggregatedKeys(aggregatedKeys):
            textRes = textRes.dyn(key)

        return textRes

    @staticmethod
    def _processAggregatedKeys(keys):
        result = []
        mergedKeys = {}
        for key in keys:
            prefix = first(p for p in CHALLENGES_AGGREGATED_KEY_PREFIXES if key.startswith(p))
            if prefix is None:
                result.append(key)
            else:
                mergedKeys[prefix] = mergedKeys.get(prefix, prefix) + key[len(prefix):]

        return sorted(result + mergedKeys.values())


class ChallengeAchievementsFormatter(ChallengeDefaultFormatter):

    @classmethod
    def _getTitle(cls, condition):
        return packTitleField(CONDITION_TEXT_RES.achievement.title)

    def _getDescriptionData(self, condition):
        achievements = condition.getValue()
        if len(achievements) > 1:
            _logger.error('More than 1 achievement in condition: %s', achievements)
        achievementRecordID = first(achievements)
        _, achievementName = DB_ID_TO_RECORD[achievementRecordID]
        nameRes = ACHIEVEMENT_TEXT_RES.dyn(achievementName)
        if nameRes.exists():
            return (CONDITION_TEXT_RES.achievement, {TemplateParam.ACHIEVEMENT: backport.text(nameRes())})
        _logger.error('Missing localization for achievement: %s', achievementName)
        return super(ChallengeAchievementsFormatter, self)._getDescriptionData(condition)

    @classmethod
    def _getIconKey(cls, condition=None):
        return ConditionIcon.ACHIEVEMENT