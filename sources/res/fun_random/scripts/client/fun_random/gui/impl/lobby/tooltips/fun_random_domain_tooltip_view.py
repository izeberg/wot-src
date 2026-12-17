from __future__ import absolute_import
import typing
from battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view import ModifiersDomainTooltipView
from fun_random.gui.feature.util.fun_mixins import FunSubModeHolder
from fun_random.gui.feature.util.fun_wrappers import hasHoldingSubMode
from fun_random.gui.shared.fun_system_factory import collectModifiersDomainTooltip
if typing.TYPE_CHECKING:
    from frameworks.wulf import View
    from fun_random.gui.feature.sub_modes.base_sub_mode import IFunSubMode

def createFunDomainTooltip(modifiersDomain, subMode):
    factory = collectModifiersDomainTooltip(subMode.getSubModeImpl()) if subMode is not None else None
    view = factory(modifiersDomain, subMode) if factory is not None else None
    return view or FunRandomDomainTooltipView(modifiersDomain, subModeID=subMode.getSubModeID() if subMode is not None else None)


class FunRandomDomainTooltipView(ModifiersDomainTooltipView, FunSubModeHolder):

    @hasHoldingSubMode()
    def getModifiersDataProvider(self):
        return self.getHoldingSubMode().getModifiersDataProvider()

    def _onLoading(self, subModeID=None):
        self.catchSubMode(subModeID or self._funRandomCtrl.subModesHolder.getDesiredSubModeID())
        super(FunRandomDomainTooltipView, self)._onLoading()

    def _finalize(self):
        super(FunRandomDomainTooltipView, self)._finalize()
        self.releaseSubMode()