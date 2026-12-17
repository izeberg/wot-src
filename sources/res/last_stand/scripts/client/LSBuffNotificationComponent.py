from __future__ import absolute_import
from dyn_components_groups import groupComponent
from helpers import dependency
from script_component.DynamicScriptComponent import DynamicScriptComponent
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.gui.ls_gui_constants import BATTLE_CTRL_ID

@groupComponent()
class LSBuffNotificationComponent(DynamicScriptComponent):
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)

    @property
    def lsBattleGuiCtrl(self):
        return self._sessionProvider.dynamic.getControllerByID(BATTLE_CTRL_ID.LS_BATTLE_GUI_CTRL)

    @property
    def buffKey(self):
        return self.notificationData['buffKey']

    @property
    def params(self):
        data = self.notificationData
        startTime = data['startTime']
        return [ (p['key'], p['value'], startTime + p['value']) for p in data['params'] ]

    def set_notificationData(self, _):
        self._tryApplyBuff()

    def _onAvatarReady(self):
        super(LSBuffNotificationComponent, self)._onAvatarReady()
        self._tryApplyBuff()

    def onDestroy(self):
        self.lsBattleGuiCtrl.unApplyBuff((self.buffKey, self.params))
        super(LSBuffNotificationComponent, self).onDestroy()

    def _tryApplyBuff(self):
        if self.notificationData['startTime'] > 0.0:
            self.lsBattleGuiCtrl.applyBuff((self.buffKey, self.params), self.entity.id)