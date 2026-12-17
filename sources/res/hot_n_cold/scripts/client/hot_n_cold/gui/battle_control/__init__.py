from __future__ import absolute_import
from fun_random.helpers.tips import FunRandomTipsCriteria
from gui.shared.system_factory import registerBattleTipCriteria
from hot_n_cold_constants import ARENA_GUI_TYPE

def registerHotNColdBattle():
    registerBattleTipCriteria(ARENA_GUI_TYPE.HOT_N_COLD, FunRandomTipsCriteria)