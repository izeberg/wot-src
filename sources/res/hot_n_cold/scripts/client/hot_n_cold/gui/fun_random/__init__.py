from __future__ import absolute_import
from fun_random.gui.shared.fun_system_factory import registerModeAssetsPackConfigPath, registerModifiersDomainTooltip
from hot_n_cold.gui.fun_random.sub_modes import registerHotNColdSubModes
from hot_n_cold_constants import FunSubModeImpl

def registerHotNColdFunRandom():
    from hot_n_cold.gui.impl.lobby.tooltips.hot_n_cold_modifiers_tooltip_view import createHotNColdDomainTooltip
    registerModeAssetsPackConfigPath('hot_n_cold', 'hot_n_cold/gui/configs/gamemodes/fun_modes/assets_packs/fun_assets_hot_n_cold.xml')
    registerHotNColdSubModes()
    registerModifiersDomainTooltip(FunSubModeImpl.HOT_N_COLD, createHotNColdDomainTooltip)