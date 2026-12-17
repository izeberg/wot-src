from __future__ import absolute_import
import typing
from gui.battle_control.arena_info.settings import INVALIDATE_OP
from gui.Scaleform.daapi.view.battle.shared.damage_panel import DamagePanel
if typing.TYPE_CHECKING:
    from gui.battle_control.arena_info.arena_dp import ArenaDataProvider
    from gui.battle_control.arena_info.arena_vos import VehicleArenaInfoVO

class LSDamagePanel(DamagePanel):

    def updateVehiclesInfo(self, updated, arenaDP):
        updated = [ (flags, vo) for flags, vo in updated if flags & INVALIDATE_OP.VEHICLE_INFO ]
        if updated:
            super(LSDamagePanel, self).updateVehiclesInfo(updated, arenaDP)