import copy, typing, constants, personal_missions
from future.utils import itervalues, viewitems
from challenges_common import isChallengeQuest
from gui.battle_results.progress.progress_helpers import packQuestProgressData, isQuestCompleted, getPrestigeProgress, isPMOperationAndMissionEnabled
from gui.server_events.events_helpers import isPremium, isDailyQuest, isWeeklyQuest, isBattleMattersQuestID, isCommonBattleQuest
from gui.server_events.finders import getBranchByOperationId
from potapov_quests import isWithoutAwardListBranchQuest
from skeletons.gui.server_events import IEventsCache
from helpers import dependency
from personal_missions import PM_BRANCH
from gui.battle_results.progress.research import VehicleProgressHelper
from gui.impl.lobby.challenges.views_helpers import parseChallengeQuestId
from skeletons.gui.game_control import IBattlePassController
from skeletons.gui.challenges import IChallengesController
if typing.TYPE_CHECKING:
    from typing import List, Optional, Tuple
    from gui.battle_results.reusable import _ReusableInfo
    from gui.server_events.event_items import PersonalMission
    from gui.server_events.personal_missions_cache import PersonalMissionsCache

def battleMattersProgressFilter(reusable, allCommonQuests):
    commonQuestsProgress = reusable.personal.getQuestsProgress()
    if not commonQuestsProgress:
        return []
    battleMattersWithProgress = []
    for qID, qProgress in commonQuestsProgress.items():
        if isBattleMattersQuestID(qID):
            data = packQuestProgressData(qID, allCommonQuests, qProgress, isQuestCompleted(*qProgress))
            if data:
                battleMattersWithProgress.append(data)

    return battleMattersWithProgress


def dailyQuestsProgressFilter(reusable, allCommonQuests):
    commonQuestsProgress = reusable.personal.getQuestsProgress()
    if not commonQuestsProgress:
        return []
    dailyQuestsWithProgress = []
    for qID, qProgress in commonQuestsProgress.items():
        if isPremium(qID) or isDailyQuest(qID):
            data = packQuestProgressData(qID, allCommonQuests, qProgress, isQuestCompleted(*qProgress))
            if data:
                dailyQuestsWithProgress.append(data)

    return dailyQuestsWithProgress


def weeklyQuestsProgressFilter(reusable, allCommonQuests):
    commonQuestsProgress = reusable.personal.getQuestsProgress()
    if not commonQuestsProgress:
        return []
    weeklyQuestsWithProgress = []
    for qID, qProgress in commonQuestsProgress.items():
        if isWeeklyQuest(qID):
            data = packQuestProgressData(qID, allCommonQuests, qProgress, isQuestCompleted(*qProgress))
            if data:
                weeklyQuestsWithProgress.append(data)

    return weeklyQuestsWithProgress


def battlePassProgressFilter(reusable):
    battlePassController = dependency.instance(IBattlePassController)
    if battlePassController.isDisabled() or battlePassController.isPaused():
        return
    battlePassProgress = reusable.battlePassProgress
    isNewPoints = battlePassProgress.pointsAux > 0 or battlePassProgress.questPoints > 0 or battlePassProgress.bonusCapPoints > 0 or battlePassProgress.bpTopPoints > 0
    if battlePassProgress.hasProgress(battlePassProgress.currentChapterID) or isNewPoints:
        return battlePassProgress
    return


def prestigeProgressFilter(reusable):
    return getPrestigeProgress(reusable)


def _getPersonalMissionProgress(pmQuest, commonQuestsProgress):
    mainProgress = commonQuestsProgress.get(pmQuest.getMainQuestID())
    if mainProgress is None:
        return
    else:
        _, mainPrevious, mainCurrent = mainProgress
        if not mainPrevious and (not mainCurrent or max(itervalues(mainCurrent)) == 0):
            return
        updatedPMQuest = copy.deepcopy(pmQuest)
        updatedPMQuest.getConditionsProgress().update({'battlesUniqueVehicles': mainCurrent.get('battlesUniqueVehicles', {})})
        previousBonusCounts = [
         mainPrevious.get('bonusCount', 0)]
        addProgress = commonQuestsProgress.get(pmQuest.getAddQuestID())
        if addProgress is not None:
            previousBonusCounts.append(addProgress[1].get('bonusCount', 0))
        previous = dict(mainPrevious, bonusCount=min(previousBonusCounts))
        return (updatedPMQuest, isQuestCompleted(mainProgress[0], previous, mainCurrent))


@dependency.replace_none_kwargs(eventsCache=IEventsCache)
def personalMissionProgressFilter(reusable, eventsCache=None):
    personalMissions = eventsCache.getPersonalMissions()
    commonQuestsProgress = reusable.personal.getQuestsProgress()
    if not commonQuestsProgress:
        return []
    else:
        pmQuests = personalMissions.getAllQuests(PM_BRANCH.WITHOUT_AWARD_LIST_BRANCHES)
        personalMissionWithProgress = []
        processedPMIDs = set()
        for qID in commonQuestsProgress:
            if isWithoutAwardListBranchQuest(qID) and personal_missions.g_cache.isPersonalMission(qID):
                pmID = personal_missions.g_cache.getPersonalMissionIDByUniqueID(qID)
                if pmID not in processedPMIDs:
                    processedPMIDs.add(pmID)
                    currentPMQuest = pmQuests[pmID]
                    if personalMissions.isEnabled(getBranchByOperationId(currentPMQuest.getOperationID())) and isPMOperationAndMissionEnabled(currentPMQuest):
                        data = _getPersonalMissionProgress(currentPMQuest, commonQuestsProgress)
                        if data is not None:
                            personalMissionWithProgress.append(data)

        return personalMissionWithProgress


def vehicleProgressFilter(reusable):
    results = {}
    xpEarnings = reusable.personal.xpProgress
    for intCD, xpEarningsForVehicle in xpEarnings.items():
        vehicleBattleXp = xpEarningsForVehicle.get('xp', 0)
        helper = VehicleProgressHelper(intCD)
        unlockVehicles, unlockModules = helper.getReady2UnlockItems(vehicleBattleXp)
        if unlockVehicles or unlockModules:
            results[intCD] = (
             unlockVehicles, unlockModules)
        helper.clear()

    return results


def commonBattleQuestsProgressFilter(reusable, allCommonQuests):
    commonQuestsProgress = reusable.personal.getQuestsProgress()
    if not commonQuestsProgress:
        return []
    else:
        commonBattleQuestsProgress = []
        for qID, qProgress in commonQuestsProgress.items():
            quest = allCommonQuests.get(qID)
            if quest is None:
                continue
            if quest.getType() in constants.EVENT_TYPE.QUEST_RANGE and isCommonBattleQuest(quest):
                data = packQuestProgressData(qID, allCommonQuests, qProgress, isQuestCompleted(*qProgress))
                if data:
                    commonBattleQuestsProgress.append(data)

        return commonBattleQuestsProgress


@dependency.replace_none_kwargs(challenges=IChallengesController)
def challengesMissionsProgressFilter(reusable, allCommonQuests, challenges=None):
    commonQuestsProgress = reusable.personal.getQuestsProgress()
    if not challenges.isEnabled or not commonQuestsProgress:
        return []
    challengesQuestsWithProgress = []
    for qID, qProgress in viewitems(commonQuestsProgress):
        if not isChallengeQuest(qID):
            continue
        challengeID, _ = parseChallengeQuestId(qID)
        if not challengeID:
            continue
        if challenges.getChallenge(challengeID) is not None:
            data = packQuestProgressData(qID, allCommonQuests, qProgress, isQuestCompleted(*qProgress))
            if data:
                challengesQuestsWithProgress.append(data)

    return challengesQuestsWithProgress