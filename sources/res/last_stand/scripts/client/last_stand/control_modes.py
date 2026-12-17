from __future__ import absolute_import
from future.utils import lrange
import CommandMapping
from AvatarInputHandler import control_modes, VehiclesSelectionControlMode
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.gui.ls_account_settings import getSettings, AccountSettingsKeys
from last_stand.gui.ls_gui_constants import AmmoPanelSwitchPreset

class LSArcadeControlMode(control_modes.ArcadeControlMode):

    def handleKeyEvent(self, isDown, key, mods, event=None):
        cmdMap = CommandMapping.g_instance
        if cmdMap.isFired(CommandMapping.CMD_CM_VEHICLE_SWITCH_AUTOROTATION, key) and isDown:
            return False
        return super(LSArcadeControlMode, self).handleKeyEvent(isDown, key, mods, event)


class LSSniperControlMode(control_modes.SniperControlMode):

    def handleKeyEvent(self, isDown, key, mods, event=None):
        cmdMap = CommandMapping.g_instance
        if cmdMap.isFired(CommandMapping.CMD_CM_VEHICLE_SWITCH_AUTOROTATION, key) and isDown:
            return False
        return super(LSSniperControlMode, self).handleKeyEvent(isDown, key, mods, event)


class LSVehiclesSelectionControlMode(VehiclesSelectionControlMode):
    __guiSessionProvider = dependency.descriptor(IBattleSessionProvider)

    def processAmmoSelection(self, key):
        panelType = getSettings(AccountSettingsKeys.AMMO_PANEL_PRESET)
        ammoRange = lrange(CommandMapping.CMD_AMMO_CHOICE_4, CommandMapping.CMD_AMMO_CHOICE_7) if panelType == AmmoPanelSwitchPreset.PRESET_2 else lrange(CommandMapping.CMD_AMMO_CHOICE_1, CommandMapping.CMD_AMMO_CHOICE_4)
        if CommandMapping.g_instance.isFiredList(ammoRange, key):
            ammoCtrl = self.__guiSessionProvider.shared.ammo
            if ammoCtrl:
                ammoCtrl.handleAmmoChoice(key)
            return True
        return