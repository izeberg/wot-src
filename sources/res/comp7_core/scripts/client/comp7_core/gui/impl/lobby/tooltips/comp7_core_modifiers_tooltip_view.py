from __future__ import absolute_import
from battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view import ModifiersDomainTooltipView
from comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_modifiers_data_provider import Comp7CoreSubModifiers, Comp7CoreModifiersDataProvider
from gui.impl import backport
from gui.impl.gen import R
from helpers import dependency
from skeletons.gui.game_control import IComp7Controller

class Comp7CoreModifiersTooltipView(ModifiersDomainTooltipView):
    __comp7Controller = dependency.descriptor(IComp7Controller)
    __slots__ = ('__subModesProvider', )

    def __init__(self, modifiersDomain):
        super(Comp7CoreModifiersTooltipView, self).__init__(modifiersDomain)
        self.__subModesProvider = Comp7CoreSubModifiers([ (subMode, modificators.get('battleModifiersDescr', ())) for subMode, modificators in self.__comp7Controller.subModes.items()
                                                        ])

    def getModifiersDataProvider(self):
        return Comp7CoreModifiersDataProvider(self._modifiersDomain, self.__comp7Controller.battleModifiers)

    def _getModifiersGroups(self):
        groups = []
        for provider in self.__subModesProvider.providers:
            modeName = provider.getDomains()[0]
            title = backport.text(R.strings.comp7_core.battleModifiers.subMode.modifierDescription.dyn(modeName)())
            groups.append((title, provider.getDomainModifiers(modeName)))

        return groups