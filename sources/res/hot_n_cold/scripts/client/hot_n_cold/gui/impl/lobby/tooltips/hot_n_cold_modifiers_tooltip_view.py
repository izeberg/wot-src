from __future__ import absolute_import
import typing
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from hot_n_cold.gui.hot_n_cold_gui_constants import HOT_N_COLD_MODIFIERS_DOMAINS
from hot_n_cold.gui.impl.gen.view_models.views.lobby.tooltips.hot_n_cold_modifiers_tooltip_model import HotNColdModifiersTooltipModel
from hot_n_cold.gui.impl.lobby.tooltips.hot_n_cold_tooltip_packers import packModifierRows
if typing.TYPE_CHECKING:
    from typing import Optional
    from fun_random.gui.feature.sub_modes.base_sub_mode import IFunSubMode
    from hot_n_cold.gui.fun_random.sub_modes.hot_n_cold_modifiers_data_provider import HotNColdModifiersDataProvider

class HotNColdModifiersTooltipView(ViewImpl):
    __slots__ = ('__modifiersDomain', '__modifiersProvider')

    def __init__(self, modifiersDomain, modifiersProvider):
        settings = ViewSettings(layoutID=R.views.hot_n_cold.mono.lobby.tooltips.modifiers_tooltip(), model=HotNColdModifiersTooltipModel())
        self.__modifiersDomain = modifiersDomain
        self.__modifiersProvider = modifiersProvider
        super(HotNColdModifiersTooltipView, self).__init__(settings)

    @property
    def viewModel(self):
        return super(HotNColdModifiersTooltipView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(HotNColdModifiersTooltipView, self)._onLoading(*args, **kwargs)
        with self.viewModel.transaction() as (model):
            model.setModifiersDomain(self.__modifiersDomain)
            packModifierRows(self.__modifiersDomain, self.__modifiersProvider, model.getRows())

    def _finalize(self):
        self.__modifiersProvider = None
        super(HotNColdModifiersTooltipView, self)._finalize()
        return


def createHotNColdDomainTooltip(modifiersDomain, subMode):
    if modifiersDomain not in HOT_N_COLD_MODIFIERS_DOMAINS:
        return None
    else:
        return HotNColdModifiersTooltipView(modifiersDomain, subMode.getModifiersDataProvider())