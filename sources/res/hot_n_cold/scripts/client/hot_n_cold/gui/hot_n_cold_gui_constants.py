from __future__ import absolute_import
from constants_utils import ConstInjector
from gui.battle_control import battle_constants
from gui.Scaleform.daapi.settings import views as sf_views
from hot_n_cold_constants import ClientDomain

class BATTLE_CTRL_ID(battle_constants.BATTLE_CTRL_ID, ConstInjector):
    HOT_N_COLD_STATE_SOUNDS_CTRL = 202


class VIEW_ALIAS(sf_views.VIEW_ALIAS, ConstInjector):
    _const_type = str
    HOT_N_COLD_BATTLE_HUD = 'hotNColdBattleHud'


HOT_N_COLD_MODIFIERS_DOMAINS = (
 ClientDomain.HOT_N_COLD_COLD,
 ClientDomain.HOT_N_COLD_HOT)