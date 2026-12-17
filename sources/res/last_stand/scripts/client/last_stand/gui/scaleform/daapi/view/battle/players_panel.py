from __future__ import absolute_import
from typing import TYPE_CHECKING
import BigWorld, BattleReplay
from PlayerEvents import g_playerEvents
from helpers import dependency
from helpers.CallbackDelayer import CallbackDelayer
from constants import ARENA_PERIOD
from last_stand.gui.scaleform.daapi.view.battle.voip_helper import LSVoipHelper
from last_stand.skeletons.ls_controller import ILSController
from gui.Scaleform.settings import ICONS_SIZES
from gui.shared.badges import buildBadge
from gui.battle_control.arena_info.interfaces import IArenaVehiclesController
from gui.battle_control import avatar_getter
from last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta import LSPlayersPanelMeta
from LSTeamInfoStatsComponent import LSTeamInfoStatsComponent
from LSArenaPhasesComponent import LSArenaPhasesComponent
if TYPE_CHECKING:
    from gui.battle_control.arena_info.arena_vos import VehicleArenaInfoVO

class LSPlayersPanel(LSPlayersPanelMeta, IArenaVehiclesController):
    __lsCtrl = dependency.descriptor(ILSController)
    _UPDATE_PERIOD = 0.2

    def __init__(self):
        super(LSPlayersPanel, self).__init__()
        self._callbackDelayer = CallbackDelayer()
        self.__isPostmortem = False
        self.__vehsCache = {}
        self.__voipHelper = LSVoipHelper(component=self)

    @property
    def arenaPhases(self):
        return LSArenaPhasesComponent.getInstance()

    @property
    def teamInfoStats(self):
        return LSTeamInfoStatsComponent.getInstance()

    @property
    def prebattleCtrl(self):
        return self.guiSessionProvider.dynamic.prebattleSetup

    def _populate(self):
        super(LSPlayersPanel, self)._populate()
        self.sessionProvider.addArenaCtrl(self)
        self.__voipHelper.populate()
        if self.teamInfoStats:
            self.teamInfoStats.onTeamHealthUpdated += self.__updateTeamPanel
        ctrl = self.sessionProvider.shared.vehicleState
        if ctrl is not None:
            ctrl.onPostMortemSwitched += self.__onPostMortemSwitched
            ctrl.onRespawnBaseMoving += self.__onRespawnBaseMoving
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.onTeammateSelectionStatuses += self.__onTeammateSelectionStatuses
            self.prebattleCtrl.onBattleStarted += self.__onBattleStarted
        self.__setInitialConfirmStatus()
        g_playerEvents.onAvatarReady += self.__updateAllTeammates
        return

    def onVoiceChatClick(self):
        self.__voipHelper.toggleChannelConnection()

    def onTalkDown(self):
        self.__voipHelper.toggleMute(False)

    def onTalkUp(self):
        self.__voipHelper.toggleMute(True)

    def _dispose(self):
        self.__voipHelper.dispose()
        self.__voipHelper = None
        if self.teamInfoStats:
            self.teamInfoStats.onTeamHealthUpdated -= self.__updateTeamPanel
        ctrl = self.sessionProvider.shared.vehicleState
        if ctrl is not None:
            ctrl.onPostMortemSwitched -= self.__onPostMortemSwitched
            ctrl.onRespawnBaseMoving -= self.__onRespawnBaseMoving
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.onTeammateSelectionStatuses -= self.__onTeammateSelectionStatuses
            self.prebattleCtrl.onBattleStarted -= self.__onBattleStarted
        g_playerEvents.onAvatarReady -= self.__updateAllTeammates
        self._callbackDelayer.destroy()
        self._callbackDelayer = None
        self.__vehsCache.clear()
        self.sessionProvider.removeArenaCtrl(self)
        super(LSPlayersPanel, self)._dispose()
        return

    def invalidateVehiclesInfo(self, _):
        self.__updateAllTeammates()

    def invalidateArenaInfo(self):
        self.invalidateVehiclesInfo(self.sessionProvider.getArenaDP())

    def addVehicleInfo(self, vo, _):
        self.__updateTeammate(vo, vo.vehicleType.maxHealth)

    def updateVehiclesInfo(self, updated, arenaDP):
        teamInfoStats = self.teamInfoStats
        for _, vInfo in updated:
            health = self.__getCurrentHealth(teamInfoStats, vInfo)
            self.__updateTeammate(vInfo, health)

    def __onBattleStarted(self):
        self.__setConfirmStatusForAll(True)

    def __setInitialConfirmStatus(self):
        periodCtrl = self.sessionProvider.shared.arenaPeriod
        if periodCtrl is not None and periodCtrl.getPeriod() >= ARENA_PERIOD.BATTLE:
            self.__setConfirmStatusForAll(True)
            return
        else:
            if not self.__isVehicleSwitchEnabled():
                self.__setConfirmStatusForAll(True)
                return
            vehSwitchComponent = self.__getVehicleSwitchComponent()
            if vehSwitchComponent is None:
                self.__setConfirmStatusForAll(False)
                return
            arenaDP = self.guiSessionProvider.getArenaDP()
            statuses = {vInfo.vehicleID:vehSwitchComponent.checkVehicleConfirmation(vInfo.vehicleID) for vInfo in arenaDP.getVehiclesInfoIterator()}
            self.__onTeammateSelectionStatuses(statuses)
            return

    def __setConfirmStatusForAll(self, isConfirmed):
        arenaDP = self.guiSessionProvider.getArenaDP()
        statuses = {vInfo.vehicleID:isConfirmed for vInfo in arenaDP.getVehiclesInfoIterator()}
        self.__onTeammateSelectionStatuses(statuses)

    def __onTeammateSelectionStatuses(self, statuses):
        for vehicleID, status in statuses.items():
            self.as_setPlayerConfirmedVehicleSelectionS(vehicleID, bool(status))

    def __isVehicleSwitchEnabled(self):
        return self.__lsCtrl.getModeSettings().isPrebattleVehicleSwitchEnabled

    @staticmethod
    def __getVehicleSwitchComponent():
        arena = avatar_getter.getArena()
        teamInfo = arena.teamInfo if arena is not None else None
        if teamInfo is None:
            return
        else:
            return teamInfo.TeamInfoInBattleVehicleSwitch

    @staticmethod
    def __getCurrentHealth(teamInfoStats, vInfo):
        teamhealth = teamInfoStats.getTeamHealth() if teamInfoStats is not None else {}
        return next((info['value'] for info in teamhealth if info['id'] == vInfo.vehicleID), vInfo.vehicleType.maxHealth)

    def __updateAllTeammates(self):
        arenaDP = self.guiSessionProvider.getArenaDP()
        vInfos = arenaDP.getVehiclesInfoIterator()
        teammateInfos = (v for v in vInfos if v.player.accountDBID > 0 and arenaDP.isAlly(v.vehicleID))
        teamInfoStats = self.teamInfoStats
        for vInfo in teammateInfos:
            health = self.__getCurrentHealth(teamInfoStats, vInfo)
            self.__updateTeammate(vInfo, health)
            self.__vehsCache.update({vInfo.vehicleID: health})

    def __updateTeamPanel(self):
        self._callbackDelayer.delayCallback(self._UPDATE_PERIOD, self.__updateTeamPanelImpl)

    def __updateTeamPanelImpl(self, forceUpdate=False):
        if BattleReplay.g_replayCtrl.isPlaying and BattleReplay.g_replayCtrl.isTimeWarpInProgress:
            return
        arenaDP = self.guiSessionProvider.getArenaDP()
        teamhealth = self.teamInfoStats.getTeamHealth()
        for info in teamhealth:
            vInfo = arenaDP.getVehicleInfo(info['id'])
            self.__setVehicleHealth(vInfo, info['value'], forceUpdate)

    def __setVehicleHealth(self, vInfo, health, forceUpdate):
        prevHealth = self.__vehsCache.get(vInfo.vehicleID)
        if not forceUpdate and prevHealth is not None and prevHealth == health:
            return
        else:
            self.__vehsCache.update({vInfo.vehicleID: health})
            if not vInfo.isObserver():
                self.as_setPlayerPanelHpS(vInfo.vehicleID, self.__getVehicleMaxHealth(vInfo), health)
            if health <= 0:
                self.as_setPlayerDeadS(vInfo.vehicleID)
            return

    def __getVehicleMaxHealth(self, vInfo):
        vehicle = BigWorld.entities.get(vInfo.vehicleID)
        if vehicle is not None:
            return vehicle.maxHealth
        else:
            return vInfo.vehicleType.maxHealth

    def __updateTeammate(self, vInfo, hpCurrent):
        arenaDP = self.guiSessionProvider.getArenaDP()
        if arenaDP.isEnemyTeam(vInfo.team):
            return
        else:
            playerVehicleID = avatar_getter.getPlayerVehicleID()
            isSelf = vInfo.vehicleID == playerVehicleID
            playerSquad = arenaDP.getVehicleInfo(playerVehicleID).squadIndex
            isSquad = False
            if playerSquad > 0 and playerSquad == vInfo.squadIndex or playerSquad == 0 and vInfo.vehicleID == playerVehicleID:
                isSquad = True
            badgeID = vInfo.selectedBadge
            badge = buildBadge(badgeID, vInfo.getBadgeExtraInfo())
            badgeVO = badge.getBadgeVO(ICONS_SIZES.X24, {'isAtlasSource': True}, shortIconName=True) if badge else None
            suffixBadgeId = vInfo.selectedSuffixBadge
            playerName = vInfo.player.name
            if vInfo.player.clanAbbrev:
                playerName = ('{}[{}]').format(vInfo.player.name, vInfo.player.clanAbbrev)
            self.as_setPlayerPanelInfoS({'vehID': vInfo.vehicleID, 'name': playerName, 
               'badgeVO': badgeVO, 
               'suffixBadgeIcon': ('badge_{}').format(suffixBadgeId) if suffixBadgeId else '', 
               'suffixBadgeStripIcon': ('strip_{}').format(suffixBadgeId) if suffixBadgeId else '', 
               'nameVehicle': vInfo.vehicleType.shortName, 
               'typeVehicle': vInfo.vehicleType.classTag, 
               'hpMax': vInfo.vehicleType.maxHealth, 
               'hpCurrent': hpCurrent, 
               'isSelf': isSelf, 
               'isSquad': isSquad, 
               'squadIndex': vInfo.squadIndex, 
               'isPostMortem': self.__isPostmortem})
            return

    def __onPostMortemSwitched(self, noRespawnPossible, respawnAvailable):
        self.__isPostmortem = True
        self.as_setPostmortemS(True)

    def __onRespawnBaseMoving(self):
        self.__isPostmortem = False
        self.as_setPostmortemS(False)