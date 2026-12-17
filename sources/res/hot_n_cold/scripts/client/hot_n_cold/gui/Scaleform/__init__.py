from __future__ import absolute_import
from gui.Scaleform.daapi.settings import config as sf_config
from gui.shared.system_factory import registerScaleformBattlePackages
from hot_n_cold_constants import ARENA_GUI_TYPE

def registerHotNColdScaleform():
    registerScaleformBattlePackages(ARENA_GUI_TYPE.HOT_N_COLD, sf_config.BATTLE_PACKAGES + ('fun_random.gui.Scaleform.daapi.view.battle', ))