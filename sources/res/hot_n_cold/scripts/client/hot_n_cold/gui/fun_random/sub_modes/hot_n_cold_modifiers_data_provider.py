from __future__ import absolute_import
import typing
from battle_modifiers.gui.feature.modifiers_data_provider import ModifiersDataProvider
if typing.TYPE_CHECKING:
    from typing import Any, Optional, Tuple
    from hot_n_cold_common.hot_n_cold_config import HotNColdConfigModel

class HotNColdModifiersDataProvider(ModifiersDataProvider):
    __slots__ = ('__config', )

    def __init__(self, battleModifiersDescr=(), config=None):
        super(HotNColdModifiersDataProvider, self).__init__(battleModifiersDescr)
        self.__config = config

    def getConfig(self):
        return self.__config