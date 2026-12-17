from __future__ import absolute_import
from fun_random.gui.shared.fun_system_factory import registerFunRandomSubMode
from hot_n_cold_constants import FunSubModeImpl
from hot_n_cold.gui.fun_random.sub_modes.hot_n_cold_sub_mode import HotNColdSubMode

def registerHotNColdSubModes():
    registerFunRandomSubMode(FunSubModeImpl.HOT_N_COLD, HotNColdSubMode)