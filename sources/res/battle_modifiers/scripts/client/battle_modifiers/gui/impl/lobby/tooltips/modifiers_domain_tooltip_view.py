from __future__ import absolute_import
import typing
from battle_modifiers.gui.impl.lobby.feature.helpers import packModifierModel
from battle_modifiers.gui.impl.gen.view_models.views.lobby.tooltips.modifiers_domain_tooltip_view_model import ModifiersDomainTooltipViewModel
from battle_modifiers.gui.impl.gen.view_models.views.lobby.tooltips.modifiers_group_model import ModifiersGroupModel
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
if typing.TYPE_CHECKING:
    from typing import Iterable, Tuple
    from battle_modifiers.gui.feature.modifiers_data_provider import ModifiersDataProvider
    from battle_modifiers.gui.impl.gen.view_models.views.lobby.feature.modifier_model import ModifierModel
    from battle_modifiers_ext.battle_modifiers import ModifierBase
    from frameworks.wulf import Array

class ModifiersDomainTooltipView(ViewImpl):
    __slots__ = ('_modifiersDomain', )

    def __init__(self, modifiersDomain, *args, **kwargs):
        settings = ViewSettings(layoutID=R.views.battle_modifiers.mono.lobby.tooltips.modifiers_domain_tooltip(), model=ModifiersDomainTooltipViewModel(), args=args, kwargs=kwargs)
        self._modifiersDomain = modifiersDomain
        super(ModifiersDomainTooltipView, self).__init__(settings)

    def _finalize(self):
        self._modifiersDomain = None
        super(ModifiersDomainTooltipView, self)._finalize()
        return

    @property
    def viewModel(self):
        return self.getViewModel()

    def getModifiersDataProvider(self):
        raise NotImplementedError

    def _getModifiersGroups(self):
        return ()

    def _onLoading(self, *args, **kwargs):
        super(ModifiersDomainTooltipView, self)._onLoading(*args, **kwargs)
        with self.viewModel.transaction() as (model):
            model.setModifiersDomain(self._modifiersDomain)
            self.__invalidateModifiers(model.getModifiers())
            self.__invalidateModifiersGroups(model.getModifiersGroups())

    def __invalidateModifiers(self, modifiers):
        modifiersProvider = self.getModifiersDataProvider()
        rawModifiers = () if modifiersProvider is None else modifiersProvider.getDomainModifiers(self._modifiersDomain)
        self.__fillModifiers(modifiers, rawModifiers)
        modifiers.invalidate()
        return

    def __invalidateModifiersGroups(self, groups):
        groups.clear()
        for title, rawModifiers in self._getModifiersGroups():
            group = ModifiersGroupModel()
            group.setTitle(title)
            self.__fillModifiers(group.getModifiers(), rawModifiers)
            groups.addViewModel(group)

        groups.invalidate()

    @staticmethod
    def __fillModifiers(modifiers, rawModifiers):
        modifiers.clear()
        for modifier in rawModifiers:
            modifiers.addViewModel(packModifierModel(modifier))