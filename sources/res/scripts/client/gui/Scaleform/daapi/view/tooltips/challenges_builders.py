from __future__ import absolute_import
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS
from gui.shared.tooltips import contexts
from gui.shared.tooltips.builders import TooltipWindowBuilder
from gui.shared.tooltips.challenges import ChallengeAccessTokenTooltipContent
__all__ = ('getTooltipBuilders', )

def getTooltipBuilders():
    return (
     TooltipWindowBuilder(TOOLTIPS_CONSTANTS.CHALLENGE_ACCESS_TOKEN, None, ChallengeAccessTokenTooltipContent(contexts.ToolTipContext(None))),)