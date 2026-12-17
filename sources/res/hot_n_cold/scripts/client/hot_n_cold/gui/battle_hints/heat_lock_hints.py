from __future__ import absolute_import
import BigWorld
from hints.battle.schemas.base import ClientHintModel, ClientHintSchema
from hot_n_cold.gui.battle_watch import isWatchingBattle

class HotNColdHeatLockHintModel(ClientHintModel):
    __slots__ = ()

    def validate(self, *args, **kwargs):
        return super(HotNColdHeatLockHintModel, self).validate(*args, **kwargs) and self._isWatchingTheBattle()

    def _isWatchingTheBattle(self):
        player = BigWorld.player()
        arena = getattr(player, 'arena', None)
        if arena is None:
            return False
        else:
            vehicle = player.getVehicleAttached()
            if vehicle is None:
                return False
            return isWatchingBattle(arena.period, vehicle, self._sessionProvider.shared.killCamCtrl)


heatLockHintSchema = ClientHintSchema[HotNColdHeatLockHintModel](modelClass=HotNColdHeatLockHintModel)