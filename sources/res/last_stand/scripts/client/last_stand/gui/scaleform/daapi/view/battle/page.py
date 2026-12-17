from __future__ import absolute_import
import BattleReplay, weakref
from typing import TYPE_CHECKING
from debug_utils import LOG_DEBUG
from constants import ARENA_PERIOD
from gui.Scaleform.daapi.view.battle.classic.page import DynamicAliases
from gui.Scaleform.daapi.view.battle.shared import drone_music_player, finish_sound_player
from gui.Scaleform.daapi.view.battle.shared.indicators import createPredictionIndicator
from gui.Scaleform.daapi.view.battle.shared.page import ComponentsConfig
from gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player import StartCountdownSoundPlayer
from gui.Scaleform.genConsts.BATTLE_VIEW_ALIASES import BATTLE_VIEW_ALIASES
from gui.Scaleform.framework.entities.View import ViewKey
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.battle_control import avatar_getter
from gui.battle_control.battle_constants import BATTLE_CTRL_ID, FEEDBACK_EVENT_ID
from gui.impl.gen import R
from last_stand.skeletons.ls_controller import ILSController
from last_stand.gui.impl.battle.full_stats import FullEventStatsWindow, FullEventStatsView
from last_stand.gui.impl.battle.battle_loading_view import BattleLoadingWindow
from last_stand.gui.scaleform.daapi.view.battle.indicators import lsCreateDamageIndicator
from last_stand.gui.scaleform.daapi.view.battle.vehicle_selector import LSVehicleSelector
from last_stand.gui.scaleform.daapi.view.battle.markers2d.manager import LSMarkersManager
from last_stand.gui.scaleform.daapi.view.battle.players_panel import LSPlayersPanel
from last_stand.gui.scaleform.daapi.view.battle.shared.crosshair import LSCrosshairPanelContainer
from last_stand.gui.scaleform.daapi.view.meta.LastStandBattlePageMeta import LastStandBattlePageMeta
from last_stand.gui.scaleform.genConsts.LS_BATTLE_VIEW_ALIASES import LS_BATTLE_VIEW_ALIASES as LS_ALIASES
from helpers import dependency
from skeletons.gui.impl import IGuiLoader
from skeletons.gui.battle_session import IBattleSessionProvider
from PlayerEvents import g_playerEvents
import CommandMapping
if TYPE_CHECKING:
    from typing import Optional
    from gui.battle_control.arena_info.interfaces import IPrebattleSetupController

class _ComponentsConfig(ComponentsConfig):

    def __init__(self):
        super(_ComponentsConfig, self).__init__((
         (
          BATTLE_CTRL_ID.ARENA_PERIOD,
          (
           BATTLE_VIEW_ALIASES.PREBATTLE_TIMER,
           DynamicAliases.PREBATTLE_TIMER_SOUND_PLAYER,
           BATTLE_VIEW_ALIASES.BATTLE_END_WARNING_PANEL,
           BATTLE_VIEW_ALIASES.HINT_PANEL,
           DynamicAliases.DRONE_MUSIC_PLAYER,
           LS_ALIASES.LS_PLAYERS_PANEL)),
         (
          BATTLE_CTRL_ID.PERKS, (BATTLE_VIEW_ALIASES.SITUATION_INDICATORS,)),
         (
          BATTLE_CTRL_ID.TEAM_BASES,
          (
           BATTLE_VIEW_ALIASES.TEAM_BASES_PANEL,
           DynamicAliases.DRONE_MUSIC_PLAYER)),
         (
          BATTLE_CTRL_ID.CALLOUT, (BATTLE_VIEW_ALIASES.CALLOUT_PANEL,)),
         (
          BATTLE_CTRL_ID.MAPS, (BATTLE_VIEW_ALIASES.MINIMAP,)),
         (
          BATTLE_CTRL_ID.DEBUG, (BATTLE_VIEW_ALIASES.DEBUG_PANEL,)),
         (
          BATTLE_CTRL_ID.BATTLE_FIELD_CTRL,
          (
           DynamicAliases.DRONE_MUSIC_PLAYER,
           LS_ALIASES.LS_PLAYERS_PANEL)),
         (
          BATTLE_CTRL_ID.ARENA_LOAD_PROGRESS, (DynamicAliases.DRONE_MUSIC_PLAYER,)),
         (
          BATTLE_CTRL_ID.GAME_MESSAGES_PANEL, (BATTLE_VIEW_ALIASES.GAME_MESSAGES_PANEL,)),
         (
          BATTLE_CTRL_ID.AMMO,
          (
           BATTLE_VIEW_ALIASES.CONSUMABLES_PANEL,)),
         (
          BATTLE_CTRL_ID.HIT_DIRECTION,
          (
           BATTLE_VIEW_ALIASES.PREDICTION_INDICATOR, BATTLE_VIEW_ALIASES.HIT_DIRECTION)),
         (
          BATTLE_CTRL_ID.BATTLE_HINTS,
          (
           BATTLE_VIEW_ALIASES.BATTLE_HINT,
           LS_ALIASES.PINNABLE_BATTLE_HINT,
           LS_ALIASES.PROGRESS_BAR_BATTLE_HINT,
           LS_ALIASES.CONVOY_BATTLE_HINT))), viewsConfig=(
         (
          DynamicAliases.DRONE_MUSIC_PLAYER, drone_music_player.DroneMusicPlayer),
         (
          DynamicAliases.PREBATTLE_TIMER_SOUND_PLAYER, StartCountdownSoundPlayer),
         (
          BATTLE_VIEW_ALIASES.PREDICTION_INDICATOR, createPredictionIndicator),
         (
          BATTLE_VIEW_ALIASES.HIT_DIRECTION, lsCreateDamageIndicator),
         (
          LS_ALIASES.LS_PLAYERS_PANEL, LSPlayersPanel)))


_CONFIG = _ComponentsConfig()
_EXTENDED_CONFIG = _CONFIG + ComponentsConfig(config=(
 (
  BATTLE_CTRL_ID.ARENA_PERIOD, (DynamicAliases.FINISH_SOUND_PLAYER,)),
 (
  BATTLE_CTRL_ID.TEAM_BASES, (DynamicAliases.FINISH_SOUND_PLAYER,)),
 (
  BATTLE_CTRL_ID.BATTLE_FIELD_CTRL, (DynamicAliases.FINISH_SOUND_PLAYER,))), viewsConfig=(
 (
  DynamicAliases.FINISH_SOUND_PLAYER, finish_sound_player.FinishSoundPlayer),))
_EXTERNAL_COMPONENTS = (
 LSCrosshairPanelContainer, LSMarkersManager)
_POSTMORTEM_HIDE_BTN_HINTS = (
 CommandMapping.CMD_SHOW_HELP,
 CommandMapping.CMD_COMMANDER_CAM,
 CommandMapping.CMD_QUEST_PROGRESS_SHOW,
 CommandMapping.CMD_CHAT_SHORTCUT_CONTEXT_COMMAND,
 CommandMapping.CMD_SHOW_PERSONAL_RESERVES)
_BATTLE_LOADING_LAYOUT_ID = R.views.last_stand.mono.battle.battle_loading()

class LastStandBattlePage(LastStandBattlePageMeta):
    CONFIG = _CONFIG
    EXTENDED_CONFIG = _EXTENDED_CONFIG
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    __lsCtrl = dependency.descriptor(ILSController)

    def __init__(self, components=None, external=_EXTERNAL_COMPONENTS, fullStatsAlias=None):
        if components is None:
            components = self.CONFIG if self.sessionProvider.isReplayPlaying else self.EXTENDED_CONFIG
        self.__guiLoader = dependency.instance(IGuiLoader)
        self.__fullStatsIsShown = False
        self.__isVehicleSelectionConfirmed = False
        self.__selector = LSVehicleSelector(self)
        self.__visibilityManager = _ComponentsVisibilityManager(self)
        super(LastStandBattlePage, self).__init__(components=components, external=external, fullStatsAlias=None)
        return

    @property
    def hasTabScreen(self):
        view = self.__guiLoader.windowsManager.getViewByLayoutID(FullEventStatsView.getLayoutID())
        return view is not None and not view.getParentWindow().isHidden() or self.__fullStatsIsShown

    @property
    def prebattleCtrl(self):
        return self.__sessionProvider.dynamic.prebattleSetup

    @property
    def isVehicleSelectionConfirmed(self):
        return self.__isVehicleSelectionConfirmed

    @property
    def isBattleLoading(self):
        return self._isBattleLoading

    def moveSpace(self, dx, dy, dz):
        self.__selector.moveSpace(dx, dy, dz)

    def notifyCursorOver3dScene(self, isOver3dScene):
        self.__selector.notifyCursorOver3dScene(isOver3dScene)

    def notifyCursorDragging(self, isDragging):
        self.__selector.notifyCursorDragging(isDragging)

    def _populate(self):
        super(LastStandBattlePage, self)._populate()
        self.__selector.start()
        self.__updateComponentsVisibility()
        LOG_DEBUG('-=>> Last Stand battle page is created.')

    def _dispose(self):
        super(LastStandBattlePage, self)._dispose()
        self.__selector.destroy()
        self.__visibilityManager.destroy()
        LOG_DEBUG('-=>> Last Stand battle page is destroyed.')

    def reload(self):
        super(LastStandBattlePage, self).reload()
        self.__updateComponentsVisibility()

    def _switchToPostmortem(self):
        super(LastStandBattlePage, self)._switchToPostmortem()
        hintPanel = self.getComponent(BATTLE_VIEW_ALIASES.HINT_PANEL)
        if hintPanel:
            for hintBtnID in _POSTMORTEM_HIDE_BTN_HINTS:
                hintPanel.removeBtnHint(hintBtnID)

        if self.hasTabScreen:
            self._setComponentsVisibility(hidden={BATTLE_VIEW_ALIASES.POSTMORTEM_PANEL})
            self._fsToggling.add(BATTLE_VIEW_ALIASES.POSTMORTEM_PANEL)
        self.__updateComponentsVisibility()

    def _reloadPostmortem(self):
        super(LastStandBattlePage, self)._reloadPostmortem()
        if self.hasTabScreen:
            self._fsToggling.discard(BATTLE_VIEW_ALIASES.POSTMORTEM_PANEL)
        if self.sessionProvider.isReplayPlaying:
            self.as_onPostmortemActiveS(self._isInPostmortem)
        self.__updateComponentsVisibility()

    def _getComponentsVideoModeSwitching(self, ctrlMode):
        components = super(LastStandBattlePage, self)._getComponentsVideoModeSwitching(ctrlMode)
        if self.hasTabScreen:
            self._setComponentsVisibility(hidden={BATTLE_VIEW_ALIASES.ROCKET_ACCELERATOR_INDICATOR})
        return components

    def _isVehicleSwitchingEnabled(self):
        return self.__lsCtrl.getModeSettings().isPrebattleVehicleSwitchEnabled

    def _handleGUIToggled(self, event):
        if not self.hasTabScreen:
            self._toggleGuiVisible()

    def _toggleRadialMenu(self, isShown, allowAction=True):
        if self.hasTabScreen:
            return
        periodCtrl = self.sessionProvider.shared.arenaPeriod
        if periodCtrl and periodCtrl.getPeriod() <= ARENA_PERIOD.PREBATTLE:
            return
        super(LastStandBattlePage, self)._toggleRadialMenu(isShown, allowAction)

    def _toggleFullStats(self, isShown, permanent=None, tabAlias=None):
        manager = self.app.containerManager
        if manager.isModalViewsIsExists():
            return
        else:
            if self.__selector.isCarouselInFocus and self._isVehicleSwitchingEnabled() and self.prebattleCtrl is not None and not self.prebattleCtrl.isSelectionConfirmed():
                return
            ctrl = self.sessionProvider.shared.calloutCtrl
            if ctrl is not None and ctrl.isRadialMenuOpened():
                return
            if self.hasTabScreen == isShown:
                return
            if isShown:
                if manager.getViewByKey(ViewKey(VIEW_ALIAS.INGAME_MENU)):
                    return
                if self.__guiLoader.windowsManager.findWindows(lambda w: w.isModal()):
                    return
                self.__showBattlePageGFComponent(FullEventStatsView.getLayoutID(), FullEventStatsWindow)
                if not self._fsToggling:
                    self._fsToggling.update(self.as_getComponentsVisibilityS())
                if permanent is not None:
                    self._fsToggling.difference_update(permanent)
                self._setComponentsVisibility(hidden=self._fsToggling)
            else:
                self.__destroyBattlePageGFComponent(FullEventStatsView.getLayoutID())
                self._setComponentsVisibility(visible=self._fsToggling)
                self._fsToggling.clear()
            if self._isInPostmortem:
                self.as_onPostmortemActiveS(not isShown)
            if isShown:
                self.app.enterGuiControlMode(FullEventStatsView.getLayoutID(), cursorVisible=True, enableAiming=False)
            else:
                self.app.leaveGuiControlMode(FullEventStatsView.getLayoutID())
            self.__fullStatsIsShown = isShown
            self.__updateComponentsVisibility()
            return

    def _onPrebattleVehicleSelectionConfirmed(self):
        self.__isVehicleSelectionConfirmed = True
        self.__selector.hide()
        self.__updateComponentsVisibility()

    def _onBattleLoadingStart(self):
        self._toggleFullStats(isShown=False)
        self._isBattleLoading = True
        if not self._blToggling:
            self._blToggling = set(self.as_getComponentsVisibilityS())
        if not avatar_getter.isObserverSeesAll():
            self._blToggling.add(BATTLE_VIEW_ALIASES.BATTLE_MESSENGER)
        hintPanel = self.getComponent(BATTLE_VIEW_ALIASES.HINT_PANEL)
        if hintPanel and hintPanel.getActiveHint():
            self._blToggling.add(BATTLE_VIEW_ALIASES.HINT_PANEL)
        self.__showBattlePageGFComponent(_BATTLE_LOADING_LAYOUT_ID, BattleLoadingWindow)
        self._setComponentsVisibility(hidden=self._blToggling)
        self.__updateComponentsVisibility()

    def _onBattleLoadingFinish(self):
        self._toggleFullStats(isShown=False)
        self._handleBattleNotifierVisibility()
        self._isBattleLoading = False
        self.__destroyBattlePageGFComponent(_BATTLE_LOADING_LAYOUT_ID)
        self._setComponentsVisibility(visible=self._blToggling)
        self._blToggling.clear()
        for component in self._external:
            component.active(True)

        self.sessionProvider.shared.hitDirection.setVisible(True)
        self.__updateComponentsVisibility()
        periodCtrl = self.sessionProvider.shared.arenaPeriod
        isConfirmed = self.prebattleCtrl is not None and self.prebattleCtrl.isSelectionConfirmed()
        if periodCtrl.getPeriod() > ARENA_PERIOD.PREBATTLE or isConfirmed or not self._isVehicleSwitchingEnabled():
            self.__onBattleStarted()
            self._onPrebattleVehicleSelectionConfirmed()
        elif not self.sessionProvider.isReplayPlaying and not avatar_getter.isObserver():
            self.__selector.show()
        elif avatar_getter.isObserver():
            self.__selector.hide()
        return

    def _startBattleSession(self):
        super(LastStandBattlePage, self)._startBattleSession()
        ctrl = self.sessionProvider.shared.feedback
        if ctrl is not None:
            ctrl.onPlayerFeedbackReceived += self.__onPlayerFeedbackReceived
        g_playerEvents.onRoundFinished += self.__onRoundFinished
        g_playerEvents.onArenaPeriodChange += self.__onArenaPeriodChange
        self.__isVehicleSelectionConfirmed = False
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.onSelectionConfirmed += self._onPrebattleVehicleSelectionConfirmed
            self.prebattleCtrl.onBattleStarted += self.__onBattleStarted
        vehStateCtrl = self.sessionProvider.shared.vehicleState
        if vehStateCtrl is not None:
            self._battleSessionES.subscribeToEvent(vehStateCtrl.onVehicleControlling, self.__onVehicleControlling)
        return

    def _stopBattleSession(self):
        ctrl = self.sessionProvider.shared.feedback
        if ctrl is not None:
            ctrl.onPlayerFeedbackReceived -= self.__onPlayerFeedbackReceived
        g_playerEvents.onRoundFinished -= self.__onRoundFinished
        g_playerEvents.onArenaPeriodChange -= self.__onArenaPeriodChange
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.onSelectionConfirmed -= self._onPrebattleVehicleSelectionConfirmed
            self.prebattleCtrl.onBattleStarted -= self.__onBattleStarted
        super(LastStandBattlePage, self)._stopBattleSession()
        return

    def _canShowPostmortemTips(self):
        return super(LastStandBattlePage, self)._canShowPostmortemTips() or BattleReplay.g_replayCtrl.isPlaying

    def __onBattleStarted(self):
        self.as_onBattleStartedS()

    def __onArenaPeriodChange(self, period, periodEndTime, periodLength, periodAdditionalInfo):
        if self._isVehicleSwitchingEnabled():
            if not self.sessionProvider.isReplayPlaying and not avatar_getter.isObserver():
                if period <= ARENA_PERIOD.PREBATTLE:
                    self.__selector.show()
                elif period == ARENA_PERIOD.BATTLE:
                    self.__selector.hide(needExitGuiMode=True)
        if period == ARENA_PERIOD.BATTLE:
            if self.sessionProvider.isReplayPlaying:
                self._setComponentsVisibility(visible={BATTLE_VIEW_ALIASES.EVENT_TIMER})
        self.__updateComponentsVisibility(arenaPeriod=period)

    def __updateComponentsVisibility(self, arenaPeriod=None):
        self.__visibilityManager.invalidate(arenaPeriod)
        self._setComponentsVisibility(self.__visibilityManager.getVisible(), self.__visibilityManager.getHidden())

    def __showBattlePageGFComponent(self, layoutID, windowClass):
        view = self.__guiLoader.windowsManager.getViewByLayoutID(layoutID)
        if view is not None:
            view.getParentWindow().show()
        else:
            window = windowClass()
            window.load()
        return

    def __destroyBattlePageGFComponent(self, layoutID):
        view = self.__guiLoader.windowsManager.getViewByLayoutID(layoutID)
        if view is not None:
            view.destroyWindow()
        return

    def __onPlayerFeedbackReceived(self, feedback):
        for event in feedback:
            eventType = event.getType()
            if eventType == FEEDBACK_EVENT_ID.ENEMY_DAMAGED_HP_PLAYER:
                damageExtra = event.getExtra()
                if damageExtra.isDeathZone():
                    self.as_updateDamageScreenS(True)

    def __onRoundFinished(self, winningTeam, reason):
        aliases = {
         BATTLE_VIEW_ALIASES.HINT_PANEL, LS_ALIASES.PINNABLE_BATTLE_HINT, LS_ALIASES.CONVOY_BATTLE_HINT,
         LS_ALIASES.PROGRESS_BAR_BATTLE_HINT, BATTLE_VIEW_ALIASES.EVENT_TIMER}
        self._setComponentsVisibility(hidden=aliases)

    def __onVehicleControlling(self, vehicle):
        self.__updateComponentsVisibility()


class _ComponentsVisibilityManager(object):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    __lsCtrl = dependency.descriptor(ILSController)

    def __init__(self, page):
        self.__components = {BATTLE_VIEW_ALIASES.MINIMAP: self.__battleHudVisible, 
           BATTLE_VIEW_ALIASES.DAMAGE_PANEL: self.__battleHudVisible, 
           BATTLE_VIEW_ALIASES.BATTLE_DAMAGE_LOG_PANEL: self.__damageLogVisible, 
           BATTLE_VIEW_ALIASES.CONSUMABLES_PANEL: self.__ownVehiclePanelsVisible, 
           BATTLE_VIEW_ALIASES.SITUATION_INDICATORS: self.__ownVehiclePanelsVisible, 
           LS_ALIASES.POINT_COUNTER: self.__ownVehiclePanelsVisible, 
           LS_ALIASES.ROLE_PASSIVE_PANEL: self.__ownVehiclePanelsVisible, 
           LS_ALIASES.PHASE_INDICATOR: self.__phaseIndicatorVisible, 
           LS_ALIASES.OBELISK: self.__phaseIndicatorVisible, 
           LS_ALIASES.LS_PLAYERS_PANEL: self.__playersPanelVisible}
        self.__page = weakref.proxy(page)
        self.__arenaPeriod = ARENA_PERIOD.IDLE
        self.__isSelectionConfirmed = False
        self.__isVehicleSwitchEnabled = False
        self.__isBattleLoading = False
        self.__isFullStatsShown = False
        self.__isPostmortem = False
        self.__isOwnVehicleObserved = True
        self.__visible, self.__hidden = set(), set()
        self.__needUpdateState = True

    def invalidate(self, arenaPeriod=None):
        sessionProvider = self.__sessionProvider
        previous = self.__params()
        if arenaPeriod is None:
            periodCtrl = sessionProvider.shared.arenaPeriod
            arenaPeriod = periodCtrl.getPeriod() if periodCtrl is not None else ARENA_PERIOD.IDLE
        prebattleCtrl = sessionProvider.dynamic.prebattleSetup
        vehicleStateCtrl = sessionProvider.shared.vehicleState
        self.__arenaPeriod = arenaPeriod
        self.__isSelectionConfirmed = self.__page.isVehicleSelectionConfirmed or prebattleCtrl is not None and prebattleCtrl.isSelectionConfirmed()
        self.__isVehicleSwitchEnabled = self.__lsCtrl.getModeSettings().isPrebattleVehicleSwitchEnabled
        self.__isBattleLoading = self.__page.isBattleLoading
        self.__isFullStatsShown = self.__page.hasTabScreen
        self.__isPostmortem = vehicleStateCtrl is not None and vehicleStateCtrl.isInPostmortem
        self.__isOwnVehicleObserved = vehicleStateCtrl is not None and vehicleStateCtrl.getControllingVehicleID() == avatar_getter.getPlayerVehicleID()
        if previous != self.__params():
            self.__needUpdateState = True
        return

    def getVisible(self):
        if self.__needUpdateState:
            self.__updateState()
        return self.__visible & set(self.__page.components.keys())

    def getHidden(self):
        if self.__needUpdateState:
            self.__updateState()
        return self.__hidden & set(self.__page.components.keys())

    def destroy(self):
        self.__components = {}
        self.__visible = set()
        self.__hidden = set()
        self.__page = None
        self.__needUpdateState = None
        return

    def __params(self):
        return (self.__arenaPeriod, self.__isSelectionConfirmed, self.__isVehicleSwitchEnabled,
         self.__isBattleLoading, self.__isFullStatsShown, self.__isPostmortem,
         self.__isOwnVehicleObserved)

    def __updateState(self):
        visible, hidden = set(), set()
        for alias, isVisible in self.__components.items():
            if isVisible():
                visible.add(alias)
            else:
                hidden.add(alias)

        self.__visible, self.__hidden = visible, hidden
        self.__needUpdateState = False

    def __battleHudVisible(self):
        return self.__isHudShown() and not self.__isPrebattleScreenShown()

    def __damageLogVisible(self):
        return self.__battleHudVisible() and (not self.__isPostmortem or self.__isOwnVehicleObserved)

    def __ownVehiclePanelsVisible(self):
        return self.__isHudShown() and self.__arenaPeriod >= ARENA_PERIOD.PREBATTLE and not self.__isPostmortem

    def __phaseIndicatorVisible(self):
        return self.__isHudShown() and self.__arenaPeriod == ARENA_PERIOD.BATTLE

    def __playersPanelVisible(self):
        return self.__isHudShown()

    def __isHudShown(self):
        return not self.__isBattleLoading and not self.__isFullStatsShown

    def __isPrebattleScreenShown(self):
        return self.__arenaPeriod <= ARENA_PERIOD.PREBATTLE and self.__isVehicleSwitchEnabled and not self.__isSelectionConfirmed