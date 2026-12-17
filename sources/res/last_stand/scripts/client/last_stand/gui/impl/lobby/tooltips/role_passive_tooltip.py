from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl import backport
from helpers import dependency
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from last_stand.gui.impl.gen.view_models.views.lobby.tooltips.role_passive_tooltip_view_model import RolePassiveTooltipViewModel
from last_stand.skeletons.ls_role_passives_controller import ILSRolePassivesController

class RolePassiveTooltipView(ViewImpl):
    _rolePassivesController = dependency.descriptor(ILSRolePassivesController)

    def __init__(self, group):
        settings = ViewSettings(R.views.last_stand.mono.lobby.tooltips.role_passive_tooltip())
        settings.model = RolePassiveTooltipViewModel()
        super(RolePassiveTooltipView, self).__init__(settings)
        self.__group = group

    @property
    def viewModel(self):
        return super(RolePassiveTooltipView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(RolePassiveTooltipView, self)._onLoading(*args, **kwargs)
        passiveView = self._rolePassivesController.getCurrentPassiveView(self.__group)
        if passiveView is None:
            return
        else:
            with self.viewModel.transaction() as (model):
                model.setPassive(passiveView['group'])
                model.setIcon(passiveView['icon'])
                model.setRoleKey(passiveView['roleIcon'])
                tooltipData = passiveView['tooltip']
                baseLocaleFolder = R.strings.last_stand_role_passives.role_passive
                localeFolder = baseLocaleFolder.dyn(tooltipData['context']).dyn(tooltipData['group'])
                model.setDescription(backport.text(localeFolder.description(), **tooltipData['params']))
            return