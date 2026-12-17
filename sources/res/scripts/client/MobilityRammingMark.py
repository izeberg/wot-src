from __future__ import absolute_import
import typing, BigWorld
from events_handler import eventHandler
from helpers import dependency
from items.vehicle_mechanics_types import VehicleMechanicKeys, VehicleMechanicKey
from skeletons.gui.battle_session import IBattleSessionProvider
from gui.battle_control.battle_constants import VEHICLE_VIEW_STATE
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.components.vehicle_prefabs import createFixedPrefabSpawner
from vehicles.mechanics.common import IMechanicComponent
MobilityRammingMarkInfo = typing.NamedTuple('MobilityRammingMarkInfo', (
 (
  'startTime', float),
 (
  'endTime', float),
 (
  'duration', float),
 (
  'totalTime', float)))
_INACTIVE_INFO = MobilityRammingMarkInfo(0.0, 0.0, 0.0, 0.0)
_MARK_SFX_PREFAB = 'content/CGFPrefabs/Vehicle/mechanic_effects/germany/G203_mobility_ramming_mark_sfx.prefab'
EnemyMarkerInfo = typing.NamedTuple('EnemyMarkerInfo', (('duration', float),))

class MobilityRammingMark(VehicleDynamicComponent, IMechanicComponent):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(MobilityRammingMark, self).__init__()
        self.__prefabSpawner = createFixedPrefabSpawner(self.entity, self, _MARK_SFX_PREFAB)
        self._initComponent()

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.MOBILITY_RAMMING_MARK

    def onDestroy(self):
        self.__notify(False)
        super(MobilityRammingMark, self).onDestroy()

    def _onComponentAppearanceUpdate(self, **kwargs):
        super(MobilityRammingMark, self)._onComponentAppearanceUpdate(**kwargs)
        self.__notify(True)

    @eventHandler
    def onUpdateVehicleEffects(self):
        self.__notify(True)

    def __notify(self, applied):
        vehicle = self.entity
        if vehicle is None or vehicle.isDestroyed:
            return
        self.__notifyPlayerHUD(vehicle.id, applied)
        self.__notifyEnemyMarker(vehicle.id, applied)
        return

    def __notifyPlayerHUD(self, vehicleID, applied):
        if applied:
            endTime = float(self.endTime)
            totalTime = float(self.duration)
            info = MobilityRammingMarkInfo(startTime=endTime - totalTime, endTime=endTime, duration=max(0.0, endTime - BigWorld.serverTime()), totalTime=totalTime)
        else:
            info = _INACTIVE_INFO
        self.__sessionProvider.invalidateVehicleState(VEHICLE_VIEW_STATE.MOBILITY_RAMMING_MARK, info, vehicleID)

    def __notifyEnemyMarker(self, vehicleID, applied):
        feedback = self.__sessionProvider.shared.feedback
        if feedback is None:
            return
        else:
            if applied:
                endTime = float(self.endTime)
                duration = max(0.0, endTime - BigWorld.serverTime())
            else:
                duration = 0.0
            feedback.invalidateMobilityRammingMark(vehicleID, EnemyMarkerInfo(duration=duration))
            return