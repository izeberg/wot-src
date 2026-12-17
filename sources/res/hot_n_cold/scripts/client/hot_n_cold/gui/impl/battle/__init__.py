from __future__ import absolute_import
from frameworks.wulf import WindowLayer
from gui.app_loader import settings as app_settings
from gui.impl.gen import R
from gui.Scaleform.framework import ComponentSettings, ScopeTemplates, ViewSettings
from gui.Scaleform.framework.package_layout import PackageBusinessHandler
from gui.shared import EVENT_BUS_SCOPE
from hot_n_cold.gui.hot_n_cold_gui_constants import VIEW_ALIAS
from hot_n_cold.gui.impl.battle.hot_n_cold_state.hot_n_cold_state_presenter import HotNColdStatePresenter
from hot_n_cold.gui.impl.battle.hud import HotNColdHudWindow

def getContextMenuHandlers():
    return ()


def getViewSettings():
    return (
     ViewSettings(VIEW_ALIAS.HOT_N_COLD_BATTLE_HUD, HotNColdHudWindow, '', WindowLayer.MARKER, None, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.hot_n_cold.battle.hot_n_cold_state(), HotNColdStatePresenter, ScopeTemplates.DEFAULT_SCOPE))


def getBusinessHandlers():
    return (
     HotNColdHudBusinessHandler(),)


class HotNColdHudBusinessHandler(PackageBusinessHandler):
    __slots__ = ()

    def __init__(self):
        listeners = (
         (
          VIEW_ALIAS.HOT_N_COLD_BATTLE_HUD, self.loadViewByCtxEvent),)
        super(HotNColdHudBusinessHandler, self).__init__(listeners, app_settings.APP_NAME_SPACE.SF_BATTLE, EVENT_BUS_SCOPE.BATTLE)