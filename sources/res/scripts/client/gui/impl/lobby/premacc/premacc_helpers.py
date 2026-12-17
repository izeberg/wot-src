from __future__ import absolute_import
import logging
_logger = logging.getLogger(__name__)

class BattleResultsBonusConstants(object):
    MAX_MULTIPLIER = 5
    MIN_MULTIPLIER = 1
    LOST_BATTLE_BACKGROUND_MULTIPLIER = 1


def validateAdditionalBonusMultiplier(multiplier):
    if multiplier < BattleResultsBonusConstants.MIN_MULTIPLIER or multiplier > BattleResultsBonusConstants.MAX_MULTIPLIER:
        return BattleResultsBonusConstants.MIN_MULTIPLIER
    return int(multiplier)