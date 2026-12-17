from __future__ import absolute_import
from gui.battle_control.components_states.ammo import DefaultComponentAmmoState
from gui.battle_control.components_states.ammo.constants import ShellMode
from gui.battle_control.components_states.ammo.shells import DefaultAmmoMode

class ReplaceableStacksAmmoMode(DefaultAmmoMode):

    def getShellMode(self, shellIntCD):
        return ShellMode.REPLACEABLE_STACKS


class ReplaceableStacksAmmoState(DefaultComponentAmmoState):

    def __init__(self):
        super(ReplaceableStacksAmmoState, self).__init__()
        self.__ammoMode = ReplaceableStacksAmmoMode()

    def getAmmoMode(self):
        return self.__ammoMode