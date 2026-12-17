from __future__ import absolute_import
from hot_n_cold_constants import ARENA_GUI_TYPE, HOT_N_COLD_BATTLE_RESULTS_CONFIG
from fun_random_common.fun_battle_mode import FunRandomBattleMode

class HotNColdBattleMode(FunRandomBattleMode):
    _ARENA_GUI_TYPE = ARENA_GUI_TYPE.HOT_N_COLD
    _BATTLE_RESULTS_CONFIG = HOT_N_COLD_BATTLE_RESULTS_CONFIG