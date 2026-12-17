from __future__ import absolute_import
from enum import Enum, unique
from account_helpers import AccountSettings
from account_helpers.AccountSettings import ChallengesMissions
from gui import GUI_SETTINGS
from gui.impl import backport
from gui.impl.gen import R
from helpers import dependency, time_utils
from skeletons.gui.challenges import IChallengesController
TIME_BEFORE_END_OF_EXPIRATION = time_utils.ONE_DAY + time_utils.ONE_MINUTE

@unique
class ChallengeBonusTypes(Enum):
    VEHICLE = 'vehicle'
    ATTACHMENTS_SET = 'attachments_set'
    STYLE_3D = 'style_3d'
    STYLE_2D = 'style_2d'
    CREW_MEMBER = 'crew_member'
    IMPROVED_EQUIPMENT = 'improved_equipment'
    GOLD = 'gold'
    CREDITS = 'credits'
    CRYSTAL = 'crystal'
    FREE_XP = 'freeXP'
    EQUIP_COIN = 'equipCoin'

    @classmethod
    def hasValue(cls, value):
        return value in cls._value2member_map_


def getSettings(settingName, defaultValue=None):
    settings = AccountSettings.getSettings(ChallengesMissions.SETTINGS)
    return settings.get(settingName, defaultValue)


def setSettings(settingName, value):
    settings = AccountSettings.getSettings(ChallengesMissions.SETTINGS)
    settings[settingName] = value
    AccountSettings.setSettings(ChallengesMissions.SETTINGS, settings)


def setVisitedChallenge(challengeID):
    settings = AccountSettings.getSettings(ChallengesMissions.SETTINGS)
    settings[ChallengesMissions.VISITED_CHALLENGES].add(challengeID)
    AccountSettings.setSettings(ChallengesMissions.SETTINGS, settings)


def getChallengesInfoUrl():
    return ('').join((GUI_SETTINGS.baseUrls['webBridgeRootURL'], GUI_SETTINGS.challenges['info']))


@dependency.replace_none_kwargs(challenges=IChallengesController)
def getChallengeAccessTokenRewardText(tokenID, challenges=None):
    challengeName = backport.text(R.strings.user_missions.hub.challenge_missions.name.default())
    challenge = challenges.getChallenge(int(tokenID.split(':')[(-1)]))
    if challenge is not None:
        challengeName = challenge.name
    return backport.text(R.strings.system_messages.challenges.accessToken.received(), challengeName=challengeName)