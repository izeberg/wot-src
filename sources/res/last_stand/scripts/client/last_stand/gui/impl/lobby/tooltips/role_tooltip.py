from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from helpers import dependency
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from last_stand.gui.impl.gen.view_models.views.lobby.tooltips.role_tooltip_view_model import RoleTooltipViewModel
from last_stand.skeletons.ls_role_passives_controller import ILSRolePassivesController

class RoleTooltipView(ViewImpl):
    _rolePassivesController = dependency.descriptor(ILSRolePassivesController)

    def __init__(self, roleKey):
        settings = ViewSettings(R.views.last_stand.mono.lobby.tooltips.role_tooltip())
        settings.model = RoleTooltipViewModel()
        super(RoleTooltipView, self).__init__(settings)
        self.__roleKey = roleKey

    @property
    def viewModel(self):
        return super(RoleTooltipView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(RoleTooltipView, self)._onLoading(*args, **kwargs)
        with self.viewModel.transaction() as (model):
            model.setRoleKey(self.__roleKey)