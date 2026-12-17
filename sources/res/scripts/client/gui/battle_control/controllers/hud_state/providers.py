from __future__ import absolute_import
import logging, typing, weakref, GUI
from Event import EventsSubscriber
from constants import ARENA_PERIOD
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.battle_control.battle_constants import TabsAliases
from gui.battle_control.controllers.hud_state.constants import HUD_STATE
from gui.shared import EVENT_BUS_SCOPE, events, g_eventBus
from helpers import dependency
from skeletons.gui.app_loader import IAppLoader
from skeletons.gui.battle_hints.battle_hints_overlap_controller import IBattleHintsOverlapController
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from typing import Any, Callable, Dict, List, Tuple
    from gui.battle_control.controllers.hud_state.controller import HudStateController
_logger = logging.getLogger(__name__)

class HudStateProvider(object):
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)
    _DEFAULTS_STATES = {}

    def __init__(self, controller):
        super(HudStateProvider, self).__init__()
        self._controller = weakref.proxy(controller)
        self._eventsSubscriber = EventsSubscriber()
        self.__listeners = []

    def getDefaults(self):
        return self._DEFAULTS_STATES.copy()

    def start(self):
        pass

    def stop(self):
        self._eventsSubscriber.unsubscribeFromAllEvents()
        while self.__listeners:
            eventType, handler, scope = self.__listeners.pop()
            g_eventBus.removeListener(eventType, handler, scope=scope)

    def _update(self, fields):
        self._controller.update(fields)

    def _addListener(self, eventType, handler, scope=EVENT_BUS_SCOPE.BATTLE):
        g_eventBus.addListener(eventType, handler, scope=scope)
        self.__listeners.append((eventType, handler, scope))


class BattleStateProvider(HudStateProvider):
    _DEFAULTS_STATES = {HUD_STATE.ARENA_PERIOD: ARENA_PERIOD.IDLE, 
       HUD_STATE.IS_REPLAY: False, 
       HUD_STATE.IS_LOADING: True, 
       HUD_STATE.IS_PREBATTLE_SETUP_ACTIVE: False, 
       HUD_STATE.IS_PREBATTLE_HIGHLIGHTS: False}

    def start(self):
        super(BattleStateProvider, self).start()
        arenaVisitor = self._sessionProvider.arenaVisitor
        arena = arenaVisitor.getArenaSubscription()
        if arena is not None:
            self._eventsSubscriber.subscribeToEvent(arena.onPeriodChange, self.__onArenaPeriodChange)
        self._update({HUD_STATE.ARENA_PERIOD: arenaVisitor.getArenaPeriod(), 
           HUD_STATE.IS_REPLAY: self._sessionProvider.isReplayPlaying})
        self._addListener(events.GameEvent.BATTLE_LOADING, self.__onBattleLoading)
        self._addListener(events.GameEvent.GO_TO_PREBATTLE_HIGHLIGHTS, self.__onPrebattleHighlightsStarted)
        self._addListener(events.GameEvent.RETURN_FROM_PREBATTLE_HIGHLIGHTS, self.__onPrebattleHighlightsFinished)
        setupsCtrl = self._sessionProvider.shared.prebattleSetups
        if setupsCtrl is not None:
            self._eventsSubscriber.subscribeToEvent(setupsCtrl.onSetupsViewVisibilityChanged, self.__onSetupsViewVisibilityChanged)
            self._update({HUD_STATE.IS_PREBATTLE_SETUP_ACTIVE: setupsCtrl.isSetupsViewShown()})
        highlightsCtrl = self._sessionProvider.dynamic.prebattleHighlightsController
        if highlightsCtrl is not None:
            self._update({HUD_STATE.IS_PREBATTLE_HIGHLIGHTS: highlightsCtrl.displayingHighlights})
        return

    def __onArenaPeriodChange(self, period, *_):
        self._update({HUD_STATE.ARENA_PERIOD: period})

    def __onBattleLoading(self, event):
        self._update({HUD_STATE.IS_LOADING: event.ctx['isShown']})

    def __onPrebattleHighlightsStarted(self, _):
        self._update({HUD_STATE.IS_PREBATTLE_HIGHLIGHTS: True})

    def __onPrebattleHighlightsFinished(self, _):
        self._update({HUD_STATE.IS_PREBATTLE_HIGHLIGHTS: False})

    def __onSetupsViewVisibilityChanged(self, isShown):
        self._update({HUD_STATE.IS_PREBATTLE_SETUP_ACTIVE: isShown})


_HELP_VIEW_ALIASES = (
 VIEW_ALIAS.INGAME_HELP, VIEW_ALIAS.INGAME_DETAILS_HELP)

class OverlaysStateProvider(HudStateProvider):
    __appLoader = dependency.descriptor(IAppLoader)
    _DEFAULTS_STATES = {HUD_STATE.IS_GUI_VISIBLE: True, 
       HUD_STATE.FULL_STATS_TAB: None, 
       HUD_STATE.IS_RADIAL_MENU_OPEN: False, 
       HUD_STATE.IS_EXTENDED_INFO_SHOWN: False, 
       HUD_STATE.IS_HELP_OPEN: False, 
       HUD_STATE.IS_CURSOR_SHOWN: False, 
       HUD_STATE.IS_EXTERNAL_UI_SUSPENDED: False}

    def __init__(self, controller):
        super(OverlaysStateProvider, self).__init__(controller)
        self.__containerManager = None
        self.__helpViews = set()
        return

    def start(self):
        super(OverlaysStateProvider, self).start()
        self._addListener(events.GameEvent.GUI_VISIBILITY, self.__onGuiVisibility)
        self._addListener(events.GameEvent.FULL_STATS, self.__onFullStats)
        self._addListener(events.GameEvent.FULL_STATS_QUEST_PROGRESS, self.__onFullStatsQuestProgress)
        self._addListener(events.GameEvent.FULL_STATS_PERSONAL_RESERVES, self.__onFullStatsPersonalReserves)
        self._addListener(events.GameEvent.RADIAL_MENU_CMD, self.__onRadialMenuCmd)
        self._addListener(events.GameEvent.SHOW_EXTENDED_INFO, self.__onShowExtendedInfo)
        self._addListener(events.ViewEventType.LOAD_VIEW, self.__onLoadView)
        self._addListener(events.GameEvent.SHOW_CURSOR, self.__onShowCursor, scope=EVENT_BUS_SCOPE.GLOBAL)
        self._addListener(events.GameEvent.HIDE_CURSOR, self.__onHideCursor, scope=EVENT_BUS_SCOPE.GLOBAL)
        self._addListener(events.GameEvent.SHOW_EXTERNAL_COMPONENTS, self.__onShowExternals, scope=EVENT_BUS_SCOPE.GLOBAL)
        self._addListener(events.GameEvent.HIDE_EXTERNAL_COMPONENTS, self.__onHideExternals, scope=EVENT_BUS_SCOPE.GLOBAL)
        shared = self._sessionProvider.shared
        calloutCtrl = shared.calloutCtrl
        if calloutCtrl is not None:
            self._eventsSubscriber.subscribeToEvent(calloutCtrl.onRadialMenuOpenChanged, self.__onRadialMenuOpenChanged)
        vehicleState = shared.vehicleState
        if vehicleState is not None:
            self._eventsSubscriber.subscribeToEvent(vehicleState.onPostMortemSwitched, self.__onPostMortemSwitched)
        self._update({HUD_STATE.IS_CURSOR_SHOWN: GUI.mcursor().visible})
        self.__watchHelpViews()
        return

    def stop(self):
        if self.__containerManager is not None:
            self.__containerManager.onViewAddedToContainer -= self.__onViewAddedToContainer
            self.__containerManager = None
        while self.__helpViews:
            self.__helpViews.pop().onDispose -= self.__onHelpViewDispose

        super(OverlaysStateProvider, self).stop()
        return

    def __onGuiVisibility(self, event):
        self._update({HUD_STATE.IS_GUI_VISIBLE: event.ctx['visible']})

    def __setFullStatsTab(self, isDown, tab):
        self._update({HUD_STATE.FULL_STATS_TAB: tab if isDown else None})
        return

    def __onFullStats(self, event):
        self.__setFullStatsTab(event.ctx['isDown'], TabsAliases.STATS)

    def __onFullStatsQuestProgress(self, event):
        self.__setFullStatsTab(event.ctx['isDown'], TabsAliases.QUESTS_PROGRESS)

    def __onFullStatsPersonalReserves(self, event):
        self.__setFullStatsTab(event.ctx['isDown'], TabsAliases.BOOSTERS)

    def __onRadialMenuCmd(self, event):
        self._update({HUD_STATE.IS_RADIAL_MENU_OPEN: event.ctx['isDown']})

    def __onShowExtendedInfo(self, event):
        self._update({HUD_STATE.IS_EXTENDED_INFO_SHOWN: event.ctx['isDown']})

    def __onRadialMenuOpenChanged(self):
        calloutCtrl = self._sessionProvider.shared.calloutCtrl
        if calloutCtrl is not None and not calloutCtrl.isRadialMenuOpened():
            self._update({HUD_STATE.IS_RADIAL_MENU_OPEN: False})
        return

    def __onPostMortemSwitched(self, *_):
        self._update({HUD_STATE.IS_RADIAL_MENU_OPEN: False})

    def __onShowCursor(self, _):
        self._update({HUD_STATE.IS_CURSOR_SHOWN: True})

    def __onHideCursor(self, _):
        self._update({HUD_STATE.IS_CURSOR_SHOWN: False})

    def __onShowExternals(self, _):
        self._update({HUD_STATE.IS_EXTERNAL_UI_SUSPENDED: False})

    def __onHideExternals(self, _):
        self._update({HUD_STATE.IS_EXTERNAL_UI_SUSPENDED: True})

    def __onLoadView(self, event):
        if event.alias in _HELP_VIEW_ALIASES:
            self.__watchHelpViews()

    def __watchHelpViews(self):
        if self.__containerManager is not None:
            return
        else:
            app = self.__appLoader.getDefBattleApp()
            containerManager = app.containerManager if app is not None else None
            if containerManager is not None:
                self.__containerManager = containerManager
                containerManager.onViewAddedToContainer += self.__onViewAddedToContainer
            return

    def __onViewAddedToContainer(self, _, pyView):
        if pyView.alias not in _HELP_VIEW_ALIASES or pyView in self.__helpViews:
            return
        self.__helpViews.add(pyView)
        pyView.onDispose += self.__onHelpViewDispose
        self._update({HUD_STATE.IS_HELP_OPEN: True})

    def __onHelpViewDispose(self, pyView):
        pyView.onDispose -= self.__onHelpViewDispose
        self.__helpViews.discard(pyView)
        self._update({HUD_STATE.IS_HELP_OPEN: bool(self.__helpViews)})


class NotificationsStateProvider(HudStateProvider):
    _DEFAULTS_STATES = {HUD_STATE.IS_STATUS_TIMER_SHOWN: False, 
       HUD_STATE.IS_BUTTON_HINT_SHOWN: False, 
       HUD_STATE.IS_CALLOUT_SHOWN: False, 
       HUD_STATE.IS_OVERLAPPED_BY_HINT: False}
    __overlapController = dependency.descriptor(IBattleHintsOverlapController)

    def start(self):
        super(NotificationsStateProvider, self).start()
        self._addListener(events.GameEvent.DESTROY_TIMERS_PANEL, self.__onDestroyTimersPanel)
        self._addListener(events.GameEvent.SHOW_BTN_HINT, self.__onShowBtnHint, scope=EVENT_BUS_SCOPE.GLOBAL)
        self._addListener(events.GameEvent.HIDE_BTN_HINT, self.__onHideBtnHint, scope=EVENT_BUS_SCOPE.GLOBAL)
        self._addListener(events.GameEvent.CALLOUT_DISPLAY_EVENT, self.__onCalloutDisplay, scope=EVENT_BUS_SCOPE.GLOBAL)
        self._eventsSubscriber.subscribeToEvent(self.__overlapController.onOverlapChanged, self.__onHintOverlapChanged)
        self._update({HUD_STATE.IS_OVERLAPPED_BY_HINT: self.__overlapController.isOverlapped})

    def __onDestroyTimersPanel(self, event):
        isShown = event.ctx['shown']
        if isShown is not None:
            self._update({HUD_STATE.IS_STATUS_TIMER_SHOWN: isShown})
        return

    def __onShowBtnHint(self, _):
        self._update({HUD_STATE.IS_BUTTON_HINT_SHOWN: True})

    def __onHideBtnHint(self, _):
        self._update({HUD_STATE.IS_BUTTON_HINT_SHOWN: False})

    def __onCalloutDisplay(self, event):
        self._update({HUD_STATE.IS_CALLOUT_SHOWN: event.ctx['isDown']})

    def __onHintOverlapChanged(self, isOverlapped):
        self._update({HUD_STATE.IS_OVERLAPPED_BY_HINT: isOverlapped})