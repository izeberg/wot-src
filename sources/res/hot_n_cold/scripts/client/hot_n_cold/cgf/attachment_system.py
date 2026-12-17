from __future__ import absolute_import
import logging, CGF
from constants import IS_CGF_DUMP, IS_EDITOR
from HotNColdBattleStateComponent import HotNColdBattleStateComponent
from hot_n_cold.hot_n_cold_attachment import HotNColdAttachmentMount
if IS_EDITOR or IS_CGF_DUMP:

    class Vehicle(object):
        pass


else:
    from Vehicle import Vehicle
_logger = logging.getLogger(__name__)

class HotNColdAttachmentSystem(CGF.System):
    BattleStateActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRo(HotNColdBattleStateComponent))
    BattleStateDeactivated = CGF.DeactivateReaction(CGF.GameObject, CGF.ReactRo(HotNColdBattleStateComponent))
    VehicleAccess = CGF.AccessReaction(CGF.GameObject, CGF.Ro(Vehicle))
    Reactions = CGF.Reactions(BattleStateDeactivated, BattleStateActivated, VehicleAccess)

    def __init__(self):
        super(HotNColdAttachmentSystem, self).__init__()
        self._mounts = {}

    def update(self):
        for go, _ in self.reaction(self.BattleStateDeactivated):
            self._destroyMount(go)

        for go, _ in self.reaction(self.BattleStateActivated):
            self._createMount(go)

    def _createMount(self, go):
        if go.uuid in self._mounts:
            return
        else:
            result = CGF.findParentWithReaction(go, self.reaction(self.VehicleAccess))
            if result is None:
                _logger.error('[HotNCold] battle state outside a vehicle, goID=%s; no attachment', go.id)
                return
            _vehGO, vehicle = result
            if vehicle is None or vehicle.isDestroyed:
                return
            self._mounts[go.uuid] = HotNColdAttachmentMount(vehicle)
            return

    def _destroyMount(self, go):
        mount = self._mounts.pop(go.uuid, None)
        if mount is not None:
            mount.destroy()
        return