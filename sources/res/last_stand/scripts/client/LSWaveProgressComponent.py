from __future__ import absolute_import
import typing
from helpers import dependency
from last_stand.gui.ls_gui_constants import BATTLE_CTRL_ID
from script_component.DynamicScriptComponent import DynamicScriptComponent
from skeletons.gui.battle_session import IBattleSessionProvider

class LSWaveProgressComponent(DynamicScriptComponent):
    guiSessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, *args, **kwargs):
        super(LSWaveProgressComponent, self).__init__(*args, **kwargs)
        self.__isStateSynced = False

    @property
    def lsBattleGuiCtrl(self):
        if not self.__isStateSynced:
            return None
        else:
            return self.guiSessionProvider.dynamic.getControllerByID(BATTLE_CTRL_ID.LS_BATTLE_GUI_CTRL)

    def _onAvatarReady(self):
        super(LSWaveProgressComponent, self)._onAvatarReady()
        self.__isStateSynced = True
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.updateEnemiesInfo(dict(self.enemiesInfo))
            self.lsBattleGuiCtrl.updateHealthBreakpoints(self.healthBreakpoints)
            self.lsBattleGuiCtrl.updateEnemiesStatus(self.enemiesStatus)
            self.lsBattleGuiCtrl.updateConvoyStatus(self.convoyStatus)
            self.lsBattleGuiCtrl.updateConvoyDistanceIndicator(self.convoyDistanceIndicator)
            self.lsBattleGuiCtrl.onConvoyHealthChanged(self.convoyHealth)
        return

    def set_enemiesInfo(self, prev):
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.updateEnemiesInfo(dict(self.enemiesInfo))
        return

    def set_healthBreakpoints(self, prev):
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.updateHealthBreakpoints(self.healthBreakpoints)
        return

    def set_enemiesStatus(self, prev):
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.updateEnemiesStatus(self.enemiesStatus)
        return

    def set_convoyStatus(self, prev):
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.updateConvoyStatus(self.convoyStatus)
        return

    def set_convoyDistanceIndicator(self, prev):
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.updateConvoyDistanceIndicator(self.convoyDistanceIndicator)
        return

    def set_convoyHealth(self, prev):
        if self.lsBattleGuiCtrl is not None:
            self.lsBattleGuiCtrl.onConvoyHealthChanged(self.convoyHealth)
        return