from __future__ import absolute_import
import typing
from script_component.DynamicScriptComponent import DynamicScriptComponent
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.gui.ls_gui_constants import BATTLE_CTRL_ID
if typing.TYPE_CHECKING:
    from last_stand.gui.battle_control.controllers.battle_gui_controller_base import LSBattleGUIControllerBase

class LSAvatarInBattleVehicleSwitch(DynamicScriptComponent):
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)

    @property
    def lsBattleGuiCtrl(self):
        return self._sessionProvider.dynamic.getControllerByID(BATTLE_CTRL_ID.LS_BATTLE_GUI_CTRL)

    def set_vehiclesExtraData(self, prev):
        if self._isAvatarReady:
            self.__updateExtraData()

    def _onAvatarReady(self):
        super(LSAvatarInBattleVehicleSwitch, self)._onAvatarReady()
        self.__updateExtraData()

    def __updateExtraData(self):
        if self.lsBattleGuiCtrl and self.vehiclesExtraData:
            self.lsBattleGuiCtrl.setPrebattleVehiclesExtraData(self.vehiclesExtraData)