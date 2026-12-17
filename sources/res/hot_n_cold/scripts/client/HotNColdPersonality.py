from __future__ import absolute_import
from gui.override_scaleform_views_manager import g_overrideScaleFormViewsConfig
from gui.prb_control.prb_utils import initBattleCtrlIDs
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from schema_manager import getSchemaManager
from hot_n_cold_common.hot_n_cold_battle_mode import HotNColdBattleMode
from hot_n_cold_common.hot_n_cold_config import hotNColdConfigSchema
from hot_n_cold_constants import ARENA_GUI_TYPE, injectConsts
from hot_n_cold.gui import hot_n_cold_gui_constants
from hot_n_cold.gui.battle_control import registerHotNColdBattle
from hot_n_cold.gui.hot_n_cold_gui_constants import VIEW_ALIAS as HOT_N_COLD_VIEW_ALIAS
from hot_n_cold.gui.fun_random import registerHotNColdFunRandom
from hot_n_cold.gui.Scaleform import registerHotNColdScaleform
from hot_n_cold.messenger.formatters import registerHotNColdFormatters

class ClientHotNColdBattleMode(HotNColdBattleMode):
    _CLIENT_BATTLE_PAGE = (
     VIEW_ALIAS.CLASSIC_BATTLE_PAGE,
     HOT_N_COLD_VIEW_ALIAS.HOT_N_COLD_BATTLE_HUD)
    _CLIENT_REPLAY_MODE_TAG = 'HotNCold'

    @property
    def _client_arenaDescrClass(self):
        from fun_random.gui.battle_control.arena_info.arena_descrs import FunRandomArenaDescription
        return FunRandomArenaDescription

    @property
    def _client_squadFinderClass(self):
        from gui.battle_control.arena_info.squad_finder import TeamScopeNumberingFinder
        return TeamScopeNumberingFinder

    @property
    def _client_battleControllersRepository(self):
        from hot_n_cold.gui.battle_control.repository import HotNColdControllerRepository
        return HotNColdControllerRepository

    @property
    def _client_DynamicObjectCacheClass(self):
        from hot_n_cold.hot_n_cold_dyn_objects import HotNColdDynObjects
        return HotNColdDynObjects

    @property
    def _client_gameControllers(self):
        from hot_n_cold.skeletons.hangar_preview import IHotNColdHangarPreview
        from hot_n_cold.hot_n_cold_hangar_preview import HotNColdHangarPreview
        return ((IHotNColdHangarPreview, HotNColdHangarPreview, False),)


def preInit():
    injectConsts(__name__)
    initBattleCtrlIDs(hot_n_cold_gui_constants, __name__)
    getSchemaManager().registerSchema(hotNColdConfigSchema)
    battleMode = ClientHotNColdBattleMode(__name__)
    battleMode.registerGuiType()
    battleMode.registerClientSquadFinder()
    battleMode.registerBattleControllersRepository()
    battleMode.registerClientReplay()
    battleMode.registerDevReplayMode()
    battleMode.registerBattleResultsConfig()
    battleMode.registerDynamicObjectCache()
    battleMode.registerGameControllers()
    registerHotNColdFunRandom()
    registerHotNColdScaleform()
    registerHotNColdBattle()
    registerHotNColdFormatters()


def init():
    g_overrideScaleFormViewsConfig.initExtensionBattlePackages(__name__, ['hot_n_cold.gui.impl.battle'], ARENA_GUI_TYPE.HOT_N_COLD)


def start():
    pass


def fini():
    pass