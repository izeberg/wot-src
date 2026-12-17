from __future__ import absolute_import
from gui.impl.lobby.user_missions.tooltips.challenges_access_tooltip import ChallengesAccessTooltip
from gui.shared.tooltips import TOOLTIP_TYPE, WulfTooltipData

class ChallengeAccessTokenTooltipContent(WulfTooltipData):

    def __init__(self, context):
        super(ChallengeAccessTokenTooltipContent, self).__init__(context, TOOLTIP_TYPE.CHALLENGE_ACCESS_TOKEN)

    def getTooltipContent(self, tokenID, *args, **kwargs):
        return ChallengesAccessTooltip(tokenID)