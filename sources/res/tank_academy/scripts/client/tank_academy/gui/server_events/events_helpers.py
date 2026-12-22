import typing
from gui import makeHtmlString
from gui.impl import backport
from gui.impl.gen import R
from gui.Scaleform.daapi.view.lobby.server_events.awards_formatters import OldStyleAwardsPacker, SimpleBonusFormatter
from gui.Scaleform.daapi.view.lobby.server_events.events_helpers import QuestPostBattleInfo
from gui.selectable_reward.constants import SELECTABLE_BONUS_NAME
from gui.server_events import conditions, formatters
from helpers import dependency, int2roman
from skeletons.gui.game_control import ITankAcademyController
from tank_academy_common.tank_academy_constants import AB_TEST_DEFAULT_GROUP_NAME, TANK_ACADEMY_OFFER_TOKEN_PREFIX
from tank_academy.gui.server_events.events_constants import TANK_ACADEMY_QUEST_PREFIX, TANK_ACADEMY_QUEST_GROUP_PREFIX

def isTankAcademyOfferVehicleToken(token):
    return token.startswith(TANK_ACADEMY_OFFER_TOKEN_PREFIX)


def isTankAcademyOfferToken(token):
    return isTankAcademyOfferVehicleToken(token) and not token.endswith('_gift')


def isTankAcademyDelayedRewardCurrencyToken(token):
    return isTankAcademyOfferVehicleToken(token) and token.endswith('_gift')


def buildTankAcademyOfferTokenPrefix(abTestGroup):
    prefix = TANK_ACADEMY_OFFER_TOKEN_PREFIX
    if abTestGroup is not None and abTestGroup != AB_TEST_DEFAULT_GROUP_NAME:
        prefix += '_' + abTestGroup
    return prefix + ':'


def isTankAcademyQuestID(questID):
    return questID.startswith(TANK_ACADEMY_QUEST_PREFIX)


def parseTankAcademyQuestID(questID):
    return _parseTankAcademyID(questID, TANK_ACADEMY_QUEST_PREFIX)


def isTankAcademyGroupID(groupID):
    return groupID.startswith(TANK_ACADEMY_QUEST_GROUP_PREFIX)


def parseTankAcademyGroupID(groupID):
    return _parseTankAcademyID(groupID, TANK_ACADEMY_QUEST_GROUP_PREFIX)


def _parseTankAcademyID(taID, taIDPrefix):
    order = -1
    abTestGroup = AB_TEST_DEFAULT_GROUP_NAME
    body = taID[len(taIDPrefix) + 1:]
    try:
        parts = body.rsplit('_', 1)
        if parts:
            order = int(parts[(-1)])
            if len(parts) == 2:
                abTestGroup = parts[(-2)]
    except ValueError:
        pass

    return (
     order, abTestGroup)


class _TankAcademyBonusFormatter(SimpleBonusFormatter):
    __tankAcademyController = dependency.descriptor(ITankAcademyController)

    def __init__(self):
        super(_TankAcademyBonusFormatter, self).__init__()
        self.__lastLabelIsOffer = False
        self.offerEndingBlock = None
        return

    def accumulateBonuses(self, bonus, event=None):
        if bonus.getName() == SELECTABLE_BONUS_NAME:
            tokens = [ token for token in bonus.getValue() if isTankAcademyOfferToken(token) ]
            if tokens:
                tokenText = R.strings.tank_academy.battleResults.token
                for token in tokens:
                    properties = self.__tankAcademyController.getOfferProperties(token)
                    level = properties.get('giftVehiclesLevel') if properties else None
                    if level:
                        resource = tokenText.premium() if 'giftPremiumVehicles' in properties else tokenText()
                        label = backport.text(resource, level=int2roman(int(level)))
                        if label:
                            self._result.append(makeHtmlString('html_templates:lobby/quests/bonuses', 'tankAcademyVehicleOffer', {'value': label}))
                            self.__lastLabelIsOffer = True

                return
        previousCount = len(self._result)
        super(_TankAcademyBonusFormatter, self).accumulateBonuses(bonus, event)
        if len(self._result) > previousCount:
            self.__lastLabelIsOffer = False
        return

    def extractFormattedBonuses(self, addLineSeparator=False):
        blocks = super(_TankAcademyBonusFormatter, self).extractFormattedBonuses(addLineSeparator)
        self.offerEndingBlock = blocks[0] if len(blocks) == 1 and self.__lastLabelIsOffer else None
        self.__lastLabelIsOffer = False
        return blocks


class TankAcademyQuestPostBattleInfo(QuestPostBattleInfo):

    def getInfo(self, svrEvents, pCur=None, pPrev=None, noProgressInfo=False):
        battleResults = R.strings.tank_academy.battleResults
        result = super(TankAcademyQuestPostBattleInfo, self).getInfo(svrEvents, pCur, pPrev, noProgressInfo)
        result['description'] = backport.text(battleResults.descr()).format(questIdx=self.event.getOrder())
        result['linkTooltip'] = backport.text(battleResults.linkBtn.tooltip())
        return result

    def _formatBonuses(self, bonuses):
        formatter = _TankAcademyBonusFormatter()
        awards = OldStyleAwardsPacker(self.event, simpleFormatter=formatter).format(bonuses)
        if awards and awards[(-1)] is formatter.offerEndingBlock:
            awards[-1] = formatters.UiElement(dict(awards[(-1)].getDict(), endline='.'))
        return awards

    def _getProgresses(self, pCur, pPrev):
        index = 0
        progresses = []
        for cond in self.event.bonusCond.getConditions().items:
            if isinstance(cond, conditions.Cumulativable):
                for _, (curProg, totalProg, diff, _) in cond.getProgressPerGroup(pCur, pPrev).iteritems():
                    if not diff:
                        continue
                    index += 1
                    progresses.append({'progrTooltip': None, 
                       'progrBarType': formatters.PROGRESS_BAR_TYPE.SIMPLE, 
                       'maxProgrVal': totalProg, 
                       'currentProgrVal': curProg, 
                       'description': '%d. %s' % (index, self.event.getConditionLbl()), 
                       'progressDiff': '+ %s' % backport.getIntegralFormat(diff), 
                       'progressDiffTooltip': backport.text(R.strings.tank_academy.battleResults.progress.tooltip())})

        return progresses