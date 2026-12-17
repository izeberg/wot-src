from __future__ import absolute_import
from gui.battle_control.controllers.hud_state.constants import HUD_STATE
from gui.battle_control.controllers.hud_state.controller import HudStateController
from gui.battle_control.controllers.hud_state.providers import HudStateProvider
from gui.shared.system_factory import collectHudStateController
__all__ = ('HUD_STATE', 'HudStateController', 'HudStateProvider', 'createHudStateController')

def createHudStateController(setup):
    controllerType = collectHudStateController(setup.arenaVisitor.gui.guiType, HudStateController)
    return controllerType()