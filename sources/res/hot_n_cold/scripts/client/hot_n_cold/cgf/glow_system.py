from __future__ import absolute_import
import typing, BattleReplay, BigWorld, CGF
from debug_utils import LOG_CURRENT_EXCEPTION, LOG_ERROR
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from HotNColdBattleStateComponent import HotNColdBattleStateComponent
from hot_n_cold.cgf.glow_blend import readGlowParams
from hot_n_cold.cgf.vehicle_glow import VehicleGlow
from hot_n_cold_common.cgf_components import CustomEmissionComponent

def _isReplayPaused():
    replayCtrl = BattleReplay.g_replayCtrl
    return replayCtrl.isPlaying and replayCtrl.isPaused


class HotNColdGlowSystem(CGF.System):
    MachineDeactivated = CGF.DeactivateReaction(CGF.GameObject, CGF.ReactRo(HotNColdBattleStateComponent))
    StateActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRo(CustomEmissionComponent))
    MachineAccess = CGF.AccessReaction(CGF.GameObject, CGF.Ro(HotNColdBattleStateComponent))
    StateIterate = CGF.IterateReaction(CGF.ActiveOnly, CGF.Ro(CustomEmissionComponent))
    Reactions = CGF.Reactions(MachineDeactivated, StateActivated, MachineAccess, StateIterate)
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(HotNColdGlowSystem, self).__init__()
        self._glows = {}
        self._machineByVehicle = {}
        self._fading = set()
        self._broken = set()
        self._killed = set()
        self._arena = None
        return

    def update(self):
        self._listenToKills()
        self._update(self.reaction(self.MachineDeactivated), self.reaction(self.StateActivated), self.reaction(self.MachineAccess))

    def destroy(self):
        if self._arena is None:
            return
        else:
            try:
                self._arena.onVehicleKilled -= self._onVehicleKilled
            except ReferenceError:
                pass

            self._arena = None
            return

    def _listenToKills(self):
        if self._arena is not None:
            return
        else:
            arena = self._sessionProvider.arenaVisitor.getArenaSubscription()
            if arena is not None:
                self._arena = arena
                arena.onVehicleKilled += self._onVehicleKilled
            return

    def _onVehicleKilled(self, victimID, *_args):
        self._killed.add(victimID)

    def _update(self, deactivated, activated, machineAccess):
        for go, _ in deactivated:
            self._forget(go.uuid)

        now = BigWorld.time()
        for go, glow in activated:
            self._aim(go, glow, machineAccess, now)

        for machineUUID in list(self._fading):
            self._step(machineUUID, now)

        self._unlightDead()

    def _aim(self, go, glow, machineAccess, now):
        machine = CGF.findParentWithReaction(go, machineAccess)
        vehicle = getattr(machine[1], 'entity', None) if machine is not None else None
        if vehicle is None:
            LOG_ERROR(("[HotNCold] glow state object outside a vehicle's machine, goID={}").format(go.id))
            return
        else:
            machineUUID = machine[0].uuid
            if machineUUID in self._broken or vehicle.isDestroyed or not vehicle.isAlive():
                return
            fade = self._glows.get(machineUUID)
            if fade is None:
                fade = self._glows[machineUUID] = VehicleGlow(vehicle.id)
                self._machineByVehicle[vehicle.id] = machineUUID
            fade.aim(readGlowParams(glow), 0.0 if _isReplayPaused() else glow.transitionTime, now)
            self._fading.add(machineUUID)
            return

    def _step(self, machineUUID, now):
        fade = self._glows[machineUUID]
        vehicle = fade.vehicle
        if vehicle is None or vehicle.isDestroyed or not vehicle.isAlive():
            self._fading.discard(machineUUID)
            return
        else:
            try:
                busy = fade.step(now)
            except Exception:
                LOG_CURRENT_EXCEPTION()
                LOG_ERROR(('[HotNCold] glow failed for vehicle {}').format(fade.vehicleID))
                self._broken.add(machineUUID)
                self._fading.discard(machineUUID)
                return

            if not busy:
                self._fading.discard(machineUUID)
            return

    def _unlightDead(self):
        if not self._killed:
            return
        else:
            pending = set()
            for vehicleID in self._killed:
                vehicle = BigWorld.entities.get(vehicleID)
                if vehicle is None or vehicle.isDestroyed:
                    continue
                if vehicle.isAlive():
                    pending.add(vehicleID)
                    continue
                machineUUID = self._machineByVehicle.pop(vehicleID, None)
                if machineUUID is None:
                    continue
                fade = self._glows.pop(machineUUID)
                self._fading.discard(machineUUID)
                try:
                    fade.unlight()
                except Exception:
                    LOG_CURRENT_EXCEPTION()
                    LOG_ERROR(('[HotNCold] glow failed for vehicle {}').format(vehicleID))

            self._killed = pending
            return

    def _forget(self, machineUUID):
        fade = self._glows.pop(machineUUID, None)
        self._fading.discard(machineUUID)
        self._broken.discard(machineUUID)
        if fade is not None and self._machineByVehicle.get(fade.vehicleID) == machineUUID:
            del self._machineByVehicle[fade.vehicleID]
        return