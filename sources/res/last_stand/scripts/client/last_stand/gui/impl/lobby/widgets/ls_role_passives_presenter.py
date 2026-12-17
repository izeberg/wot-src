from __future__ import absolute_import
import typing
from CurrentVehicle import g_currentVehicle
from helpers import dependency
from gui.impl.gen import R
from gui.impl.pub.view_component import ViewComponent
from last_stand_common.ls_utils.ls_vehicle_role_helper import getPlayerVehicleRole
from last_stand.gui.ls_account_settings import isRolePassivesSeen, setRolePassivesSeen
from last_stand.gui.impl.lobby.tooltips.role_passive_tooltip import RolePassiveTooltipView
from last_stand.gui.impl.lobby.tooltips.role_tooltip import RoleTooltipView
from last_stand.gui.impl.gen.view_models.views.lobby.widgets.role_passives_model import RolePassivesModel
from last_stand.gui.impl.gen.view_models.views.lobby.widgets.role_passive_model import RolePassiveModel
from last_stand.skeletons.ls_role_passives_controller import ILSRolePassivesController
if typing.TYPE_CHECKING:
    from frameworks.wulf import ViewEvent, View

class LSRolePassivesPresenter(ViewComponent[RolePassivesModel]):
    _rolePassivesController = dependency.descriptor(ILSRolePassivesController)

    def __init__(self):
        super(LSRolePassivesPresenter, self).__init__(model=RolePassivesModel)

    @property
    def viewModel(self):
        return super(LSRolePassivesPresenter, self).getViewModel()

    def createToolTipContent(self, event, contentID):
        if contentID == R.views.last_stand.mono.lobby.tooltips.role_passive_tooltip():
            group = event.getArgument('group', '')
            self.__markPassivesSeen()
            return RolePassiveTooltipView(group)
        if contentID == R.views.last_stand.mono.lobby.tooltips.role_tooltip():
            roleKey = event.getArgument('roleKey', '')
            return RoleTooltipView(roleKey)
        return super(LSRolePassivesPresenter, self).createToolTipContent(event, contentID)

    def _onLoading(self, *args, **kwargs):
        super(LSRolePassivesPresenter, self)._onLoading(*args, **kwargs)
        self.__fillViewModel()

    def _getEvents(self):
        return (
         (
          self._rolePassivesController.onSettingsUpdate, self.__fillViewModel),
         (
          g_currentVehicle.onChanged, self.__fillViewModel))

    def __fillViewModel(self):
        if not g_currentVehicle.isPresent():
            return
        with self.viewModel.transaction() as (model):
            roleKey = getPlayerVehicleRole(g_currentVehicle.item.descriptor.type)
            rolePassives = model.getRolePassives()
            rolePassives.clear()
            if self._rolePassivesController.isRolePassivesEnabled():
                isNew = not isRolePassivesSeen()
                currentPassiveViews = self._rolePassivesController.getCurrentPassiveViews()
                for passiveView in currentPassiveViews:
                    rolePassive = RolePassiveModel()
                    rolePassive.setGroup(passiveView['group'])
                    rolePassive.setIcon(passiveView['icon'])
                    rolePassive.setRoleIcon(passiveView['roleIcon'])
                    rolePassive.setRoleKey(roleKey)
                    rolePassive.setIsNew(isNew)
                    rolePassives.addViewModel(rolePassive)

            rolePassives.invalidate()

    def __markPassivesSeen(self):
        if isRolePassivesSeen():
            return
        setRolePassivesSeen()
        with self.viewModel.transaction() as (model):
            for rolePassive in model.getRolePassives():
                rolePassive.setIsNew(False)