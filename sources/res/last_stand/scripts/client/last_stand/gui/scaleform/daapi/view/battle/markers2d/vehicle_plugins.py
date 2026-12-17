from __future__ import absolute_import
import BigWorld
from helpers import dependency
from gui.impl.gen import R
from gui.impl import backport
from constants import ROLE_TYPE_TO_LABEL, ROLE_TYPE, ARENA_PERIOD
from account_helpers.settings_core.settings_constants import MARKERS
from gui.battle_control.battle_constants import MARKER_HIT_EVENTS
from gui.battle_control import avatar_getter
from gui.Scaleform.daapi.view.battle.shared.markers2d.plugins import SettingsPlugin
from gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins import RespawnableVehicleMarkerPlugin
from gui.Scaleform.genConsts.BATTLE_MARKER_STATES import BATTLE_MARKER_STATES
from last_stand.gui.ls_gui_constants import BATTLE_CTRL_ID, FEEDBACK_EVENT_ID
from last_stand_common.ls_utils.ls_vehicle_role_helper import getVehicleRole
from last_stand_common.last_stand_constants import LS_ROLE_PREFIX, PLAYERS_TEAM, LS_OBELISK_VEH_MARKER, LS_OBELISK_ACTIVE_TIME
from LSTeamInfoStatsComponent import LSTeamInfoStatsComponent
from last_stand.skeletons.ls_controller import ILSController
VEHICLE_MARKER = 'LSVehicleMarkerUI'

class LSSettingsPlugin(SettingsPlugin):
    __lsCtrl = dependency.descriptor(ILSController)
    __BEFORE_BATTLE_OVERRIDES = {MARKERS.ALLY: (
                    (
                     'markerAltIcon', False),
                    (
                     'markerAltLevel', False),
                    (
                     'markerAltHpIndicator', False),
                    (
                     'markerAltDamage', False),
                    ('markerAltHp', 3),
                    (
                     'markerAltVehicleName', True),
                    (
                     'markerAltPlayerName', True),
                    (
                     'markerAltAimMarker2D', False),
                    (
                     'markerBaseIcon', False),
                    (
                     'markerBaseLevel', False),
                    (
                     'markerBaseHpIndicator', False),
                    (
                     'markerBaseDamage', False),
                    ('markerBaseHp', 3),
                    (
                     'markerBaseVehicleName', True),
                    (
                     'markerBasePlayerName', True),
                    (
                     'markerBaseAimMarker2D', False))}
    __ADDITIONAL_SETTINGS = {name:(('markerAltRoleName', False), ('markerBaseRoleName', False)) for name in MARKERS.ALL()}
    __ADDITIONAL_SETTINGS_BEFORE_BATTLE = {name:(('markerAltRoleName', True), ('markerBaseRoleName', True)) for name in MARKERS.ALL()}

    def __init__(self, parentObj):
        super(LSSettingsPlugin, self).__init__(parentObj)
        self._overrides = {}
        self._additionalSettings = self.__ADDITIONAL_SETTINGS

    def start(self, *args):
        super(LSSettingsPlugin, self).start(*args)
        periodCtrl = self.sessionProvider.shared.arenaPeriod
        arenaPeriod = periodCtrl.getPeriod() if periodCtrl else None
        if arenaPeriod:
            self.__onArenaPeriodChange(arenaPeriod)
        arena = self.sessionProvider.arenaVisitor.getArenaSubscription()
        if arena is not None:
            arena.onPeriodChange += self.__onArenaPeriodChange
        return

    def stop(self):
        arena = self.sessionProvider.arenaVisitor.getArenaSubscription()
        if arena is not None:
            arena.onPeriodChange -= self.__onArenaPeriodChange
        super(LSSettingsPlugin, self).stop()
        return

    def _isVehicleSwitchingEnabled(self):
        return self.__lsCtrl.getModeSettings().isPrebattleVehicleSwitchEnabled

    def __onArenaPeriodChange(self, period, *_, **__):
        if not self._isVehicleSwitchingEnabled():
            return
        isBeforeBattle = period < ARENA_PERIOD.BATTLE
        self._overrides = self.__BEFORE_BATTLE_OVERRIDES if isBeforeBattle else {}
        self._additionalSettings = self.__ADDITIONAL_SETTINGS_BEFORE_BATTLE if isBeforeBattle else self.__ADDITIONAL_SETTINGS
        self._setMarkerSettings(notify=True)


class LSVehicleMarkerPlugin(RespawnableVehicleMarkerPlugin):
    ICON_HIT_BLOCKED = 'hit_blocked'
    IGNORE_FEEDBACKS = MARKER_HIT_EVENTS.union({FEEDBACK_EVENT_ID.VEHICLE_STUN})

    def init(self, *args):
        super(LSVehicleMarkerPlugin, self).init()
        lsBattleGuiCtrl = self.lsBattleGuiCtrl
        if lsBattleGuiCtrl:
            lsBattleGuiCtrl.onVehicleBuffIconAdded += self.__onVehicleBuffIconAdded
            lsBattleGuiCtrl.onVehicleInvulnerabilityChanged += self.__onVehicleInvulnerabilityChanged
            lsBattleGuiCtrl.onClearObeliskVehicleMarker += self._onClearObeliskMarker
        prebattleCtrl = self.sessionProvider.dynamic.prebattleSetup
        if prebattleCtrl is not None:
            prebattleCtrl.onTeammateSelectionStatuses += self.__onTeammateSelectionStatuses
            prebattleCtrl.onBattleStarted += self.__onBattleStarted
        return

    def fini(self):
        lsBattleGuiCtrl = self.lsBattleGuiCtrl
        if lsBattleGuiCtrl:
            lsBattleGuiCtrl.onVehicleBuffIconAdded -= self.__onVehicleBuffIconAdded
            lsBattleGuiCtrl.onVehicleInvulnerabilityChanged -= self.__onVehicleInvulnerabilityChanged
            lsBattleGuiCtrl.onClearObeliskVehicleMarker -= self._onClearObeliskMarker
        prebattleCtrl = self.sessionProvider.dynamic.prebattleSetup
        if prebattleCtrl is not None:
            prebattleCtrl.onTeammateSelectionStatuses -= self.__onTeammateSelectionStatuses
            prebattleCtrl.onBattleStarted -= self.__onBattleStarted
        super(LSVehicleMarkerPlugin, self).fini()
        return

    @property
    def vehicleStats(self):
        return LSTeamInfoStatsComponent.getInstance()

    @property
    def lsBattleGuiCtrl(self):
        return self.sessionProvider.dynamic.getControllerByID(BATTLE_CTRL_ID.LS_BATTLE_GUI_CTRL)

    def invalidateVehicleStatus(self, flags, vInfoVO, arenaDP):
        vehID = vInfoVO.vehicleID
        marker = self._markers.get(vehID)
        if marker is not None:
            self.__setIsPlayerLoaded(marker, vInfoVO)
        if vInfoVO.team == PLAYERS_TEAM or vInfoVO.isAlive() or BigWorld.entities.get(vehID) is not None:
            return
        self._destroyVehicleMarker(vehID)
        return

    def updateVehiclesInfo(self, updated, arenaDP):
        super(LSVehicleMarkerPlugin, self).updateVehiclesInfo(updated, arenaDP)
        for _, vInfo in updated:
            vehicleID = vInfo.vehicleID
            if vehicleID not in self._markers:
                continue
            marker = self._markers[vehicleID]
            self.__setModeSpecificData(marker, vInfo)

    def _getActiveCommandTime(self, action):
        if action == LS_OBELISK_VEH_MARKER:
            return LS_OBELISK_ACTIVE_TIME
        return super(LSVehicleMarkerPlugin, self)._getActiveCommandTime(action)

    def _hideVehicleMarker(self, vehicleID):
        vInfo = self.sessionProvider.getArenaDP().getVehicleInfo(vehicleID)
        needDestroyMarker = not vInfo or vInfo.team != PLAYERS_TEAM and not vInfo.isAlive()
        if needDestroyMarker:
            self._destroyVehicleMarker(vehicleID)
        else:
            super(LSVehicleMarkerPlugin, self)._hideVehicleMarker(vehicleID)

    def _getMarkerSymbol(self, vehicleID):
        return VEHICLE_MARKER

    def _restoreMarker(self, marker, vProxy, vInfo, guiProps):
        super(LSVehicleMarkerPlugin, self)._restoreMarker(marker, vProxy, vInfo, guiProps)
        if marker.isAlive():
            self._setMarkerBoundEnabled(marker.getMarkerID(), True)
        else:
            self._updateMarkerState(marker.getMarkerID(), 'dead', True, '')
            self._setMarkerBoundEnabled(marker.getMarkerID(), False)
            lsBattleGuiCtrl = self.lsBattleGuiCtrl
            if lsBattleGuiCtrl and lsBattleGuiCtrl.isVehicleHidden(vInfo.vehicleID):
                self._hideVehicleMarker(vehicleID=vInfo.vehicleID)

    def _getVehicleClassTag(self, vInfo):
        role = getVehicleRole(vInfo.vehicleType)
        if role is not None:
            return LS_ROLE_PREFIX + role
        else:
            return super(LSVehicleMarkerPlugin, self)._getVehicleClassTag(vInfo)

    def _getVehicleName(self, nameParts, vInfo):
        if not vInfo.player.isBot:
            return vInfo.vehicleType.shortNameWithPrefix
        return vInfo.vehicleType.name

    def _setMarkerInitialState(self, marker, vInfo):
        super(LSVehicleMarkerPlugin, self)._setMarkerInitialState(marker, vInfo)
        self.__setModeSpecificData(marker, vInfo)
        lsBattleGuiCtrl = self.lsBattleGuiCtrl
        if lsBattleGuiCtrl:
            vID = vInfo.vehicleID
            for icon in lsBattleGuiCtrl.vehicleMarkerIcons.get(vID, []):
                self.__onVehicleBuffIconAdded(vID, icon)

            if self.lsBattleGuiCtrl.isVehicleInvulnerable(vID):
                self.__onVehicleInvulnerabilityChanged(vID, True)

    def _onVehicleFeedbackReceived(self, eventID, vehicleID, value):
        if self.lsBattleGuiCtrl.isVehicleInvulnerable(vehicleID) and eventID in self.IGNORE_FEEDBACKS:
            return
        if eventID == FEEDBACK_EVENT_ID.LS_NO_HIT and vehicleID in self._markers:
            newState, _, _, isFrequent = self._getHitStateVO(eventID, vehicleID)
            stateText = backport.text(R.strings.last_stand_battle.hitMarker.useless())
            iconAnimation = self.ICON_HIT_BLOCKED
            marker = self._markers[vehicleID]
            handle = marker.getMarkerID()
            self._updateMarkerState(handle, newState, False, stateText, iconAnimation, isFrequent)
        else:
            super(LSVehicleMarkerPlugin, self)._onVehicleFeedbackReceived(eventID, vehicleID, value)

    def _onClearObeliskMarker(self, vehicleID):
        if vehicleID not in self._markers:
            return
        marker = self._markers[vehicleID]
        self._invokeMarker(marker.getMarkerID(), 'stopActionMarker')
        marker.setIsActionMarkerActive(False)

    def __onVehicleBuffIconAdded(self, vehicleId, icon):
        marker = self._markers.get(vehicleId)
        if marker is not None:
            self._invokeMarker(marker.getMarkerID(), 'showEnemyBuff', icon)
        return

    def __onVehicleInvulnerabilityChanged(self, vehicleID, isInvulnerable):
        marker = self._markers.get(vehicleID)
        if marker is not None:
            isHPVisible = not isInvulnerable
            self._invokeMarker(marker.getMarkerID(), 'setHealthBarMode', isHPVisible)
        return

    def __onTeammateSelectionStatuses(self, statuses):
        for vehicleID, status in statuses.items():
            marker = self._markers.get(vehicleID)
            if marker is not None:
                self.__updateConfirmedMarker(vehicleID, marker.getMarkerID(), status)

        return

    def __onBattleStarted(self):
        statuses = {vehicleID:False for vehicleID in self._markers}
        self.__onTeammateSelectionStatuses(statuses)

    def __updateConfirmedMarker(self, vehicleID, handle, isShown):
        self._updateStatusMarkerState(vehicleID=vehicleID, isShown=isShown, handle=handle, statusID=BATTLE_MARKER_STATES.CONFIRMED_STATE, animated=True, isSourceVehicle=False, blinkAnim=False)

    def __setModeSpecificData(self, marker, vInfo):
        self.__setRole(marker, vInfo)
        self.__setIsPlayerLoaded(marker, vInfo)
        periodCtrl = self.sessionProvider.shared.arenaPeriod
        if periodCtrl is not None and periodCtrl.getPeriod() < ARENA_PERIOD.BATTLE:
            teamInfo = avatar_getter.getArena().teamInfo
            if teamInfo is not None:
                vehSwitchComponent = teamInfo.TeamInfoInBattleVehicleSwitch
                if vehSwitchComponent is not None:
                    vehStatus = vehSwitchComponent.statuses.get(vInfo.vehicleID, False)
                    self.__onTeammateSelectionStatuses({vInfo.vehicleID: vehStatus})
        return

    def __setIsPlayerLoaded(self, marker, vInfo):
        self._invokeMarker(marker.getMarkerID(), 'setIsPlayerLoaded', vInfo.isReady())

    def __setRole(self, marker, vInfo):
        role = vInfo.vehicleType.role
        roleName = ROLE_TYPE_TO_LABEL[role] if role != ROLE_TYPE.NOT_DEFINED else None
        self._invokeMarker(marker.getMarkerID(), 'setRoleName', roleName)
        return