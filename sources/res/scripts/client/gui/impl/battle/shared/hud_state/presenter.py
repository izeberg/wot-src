from __future__ import absolute_import
import logging, typing
from constants import ARENA_PERIOD
from gui.battle_control.battle_constants import TabsAliases
from gui.battle_control.controllers.hud_state import HUD_STATE
from gui.impl.gen.view_models.views.battle.shared.hud_state.battle_state_model import ArenaPeriod
from gui.impl.gen.view_models.views.battle.shared.hud_state.hud_state_model import HudStateModel
from gui.impl.gen.view_models.views.battle.shared.hud_state.overlays_state_model import FullStatsTab
from gui.impl.pub.view_component import ViewComponent
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from typing import Any, Callable, Dict
    from gui.battle_control.controllers.hud_state import HudStateController
_logger = logging.getLogger(__name__)
FieldBinding = typing.NamedTuple('FieldBinding', [
 (
  'getSetter', typing.Callable[([HudStateModel], typing.Callable[([typing.Any], None)])]),
 (
  'converter', typing.Callable[([typing.Any], typing.Any)])])
_ARENA_PERIOD = {ARENA_PERIOD.IDLE: ArenaPeriod.IDLE, 
   ARENA_PERIOD.WAITING: ArenaPeriod.WAITING, 
   ARENA_PERIOD.PREBATTLE: ArenaPeriod.PREBATTLE, 
   ARENA_PERIOD.BATTLE: ArenaPeriod.BATTLE, 
   ARENA_PERIOD.AFTERBATTLE: ArenaPeriod.AFTERBATTLE}
_FULL_STATS_TAB = {TabsAliases.STATS: FullStatsTab.STATS, 
   TabsAliases.QUESTS_PROGRESS: FullStatsTab.QUESTSPROGRESS, 
   TabsAliases.BOOSTERS: FullStatsTab.BOOSTERS}

def _toEnum(mapping, default):
    return lambda value: mapping.get(value, default)


class HudStatePresenter(ViewComponent):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    _MODEL = HudStateModel
    _FIELDS = {HUD_STATE.ARENA_PERIOD: FieldBinding(lambda m: m.battle.setArenaPeriod, _toEnum(_ARENA_PERIOD, ArenaPeriod.IDLE)), 
       HUD_STATE.IS_REPLAY: FieldBinding(lambda m: m.battle.setIsReplay, bool), 
       HUD_STATE.IS_LOADING: FieldBinding(lambda m: m.battle.setIsLoading, bool), 
       HUD_STATE.IS_PREBATTLE_SETUP_ACTIVE: FieldBinding(lambda m: m.battle.setIsPrebattleSetupActive, bool), 
       HUD_STATE.IS_PREBATTLE_HIGHLIGHTS: FieldBinding(lambda m: m.battle.setIsPrebattleHighlights, bool), 
       HUD_STATE.IS_GUI_VISIBLE: FieldBinding(lambda m: m.overlays.setIsGuiVisible, bool), 
       HUD_STATE.FULL_STATS_TAB: FieldBinding(lambda m: m.overlays.setFullStatsTab, _toEnum(_FULL_STATS_TAB, FullStatsTab.NONE)), 
       HUD_STATE.IS_RADIAL_MENU_OPEN: FieldBinding(lambda m: m.overlays.setIsRadialMenuOpen, bool), 
       HUD_STATE.IS_EXTENDED_INFO_SHOWN: FieldBinding(lambda m: m.overlays.setIsExtendedInfoShown, bool), 
       HUD_STATE.IS_HELP_OPEN: FieldBinding(lambda m: m.overlays.setIsHelpOpen, bool), 
       HUD_STATE.IS_CURSOR_SHOWN: FieldBinding(lambda m: m.overlays.setIsCursorShown, bool), 
       HUD_STATE.IS_EXTERNAL_UI_SUSPENDED: FieldBinding(lambda m: m.overlays.setIsExternalUiSuspended, bool), 
       HUD_STATE.IS_STATUS_TIMER_SHOWN: FieldBinding(lambda m: m.notifications.setIsStatusTimerShown, bool), 
       HUD_STATE.IS_BUTTON_HINT_SHOWN: FieldBinding(lambda m: m.notifications.setIsButtonHintShown, bool), 
       HUD_STATE.IS_CALLOUT_SHOWN: FieldBinding(lambda m: m.notifications.setIsCalloutShown, bool), 
       HUD_STATE.IS_OVERLAPPED_BY_HINT: FieldBinding(lambda m: m.notifications.setIsOverlappedByHint, bool)}

    def __init__(self):
        super(HudStatePresenter, self).__init__(model=self._MODEL)

    @property
    def viewModel(self):
        return super(HudStatePresenter, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(HudStatePresenter, self)._onLoading(*args, **kwargs)
        ctrl = self.__getController()
        if ctrl is not None:
            self.__applyState(ctrl.getState())
        return

    def _getEvents(self):
        ctrl = self.__getController()
        if ctrl is None:
            return ()
        else:
            return (
             (
              ctrl.onStateChanged, self.__onStateChanged),)

    def __getController(self):
        return self.__sessionProvider.shared.hudStateCtrl

    def __onStateChanged(self, diff):
        self.__applyState(diff)

    def __applyState(self, fields):
        with self.viewModel as (model):
            for field, value in fields.items():
                binding = self._FIELDS.get(field)
                if binding is None:
                    _logger.debug('HUD state field %s has no binding in %s', field, type(self).__name__)
                    continue
                binding.getSetter(model)(binding.converter(value))

        return