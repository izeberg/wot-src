from __future__ import absolute_import
from future.utils import lmap
from typing import Dict, List, Optional, Callable
from holiday_ops_common.settings import PiggyBankConsts

class PiggyBankConfig(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config

    def getItems(self):
        return lmap(PiggyBankItem, self._config)

    def getItemByIndex(self, idx):
        if 0 <= idx < len(self._config):
            return PiggyBankItem(self._config[idx])
        else:
            return


class PiggyBankItem(object):
    __slots__ = ('_config', )

    def __init__(self, config):
        self._config = config

    def getID(self):
        return self._config.get(PiggyBankConsts.ID, None)

    def getDependencies(self):
        return self._config.get(PiggyBankConsts.DEPENDENCIES, None)

    def getRewards(self):
        return self._config.get(PiggyBankConsts.REWARDS, None)

    def isActiveItem(self, dependenciesChecker=None):
        dependencies = self.getDependencies()
        if dependenciesChecker is None or dependencies is None:
            return True
        return dependenciesChecker(dependencies)