from __future__ import absolute_import
from skeletons.gui.game_control import IGameController
from last_stand.gui.role_passives.contract import ILSRolePassivesData

class ILSRolePassivesController(IGameController, ILSRolePassivesData):
    onSettingsUpdate = None

    def getCurrentPassiveViews(self):
        raise NotImplementedError

    def getCurrentPassiveView(self, group):
        raise NotImplementedError

    def getCurrentPassiveStatus(self, group):
        raise NotImplementedError