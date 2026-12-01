from __future__ import absolute_import
from typing import Optional, List, Dict, Tuple
from holiday_ops_common.settings import SackOwnerConsts

class SackOwnerConfig(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config

    def getTokenName(self):
        return self._config.get(SackOwnerConsts.TOKEN_NAME)

    def getLevels(self):
        return self._config.get(SackOwnerConsts.LEVELS, [])

    def _getLevelOrNone(self, level):
        levels = self.getLevels()
        if level < 0 or level >= len(levels):
            return None
        return levels[level]

    def getLevelLootboxCategory(self, level):
        levelConfig = self._getLevelOrNone(level)
        if levelConfig:
            return levelConfig.get(SackOwnerConsts.LEVEL_LOOTBOX)
        else:
            return

    def getLevelPrice(self, level):
        levelConfig = self._getLevelOrNone(level)
        if levelConfig:
            return levelConfig.get(SackOwnerConsts.LEVEL_PRICE)
        else:
            return

    def getLevelToys(self, level):
        levelConfig = self._getLevelOrNone(level)
        if levelConfig:
            return levelConfig.get(SackOwnerConsts.LEVEL_TOYS)
        else:
            return

    def getLevelBonuses(self, level):
        levelConfig = self._getLevelOrNone(level)
        if levelConfig:
            return levelConfig.get(SackOwnerConsts.LEVEL_BONUSES)
        else:
            return