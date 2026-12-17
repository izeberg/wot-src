from __future__ import absolute_import
import typing, BigWorld
from cgf_state_machine.transitions_base import TransitionBase
from hot_n_cold_common.cgf_components import HotNColdVehicleStateComponent
if typing.TYPE_CHECKING:
    from typing import Optional
    import CGF

def ownVehicleState(gameObject):
    if gameObject is None or not gameObject.valid:
        return
    return gameObject.findWrite(HotNColdVehicleStateComponent)


class _TimedExpiryTransition(TransitionBase):
    _KIND = None

    def __init__(self):
        super(_TimedExpiryTransition, self).__init__()
        self._gameObject = None
        self._enteredAt = None
        return

    def activate(self, gameObject):
        self._gameObject = gameObject
        self._enteredAt = BigWorld.time()
        vehState = ownVehicleState(gameObject)
        if vehState is not None:
            vehState.expiryKinds.add(self._KIND)
        return

    def deactivate(self):
        vehState = ownVehicleState(self._gameObject)
        if vehState is not None:
            vehState.expiryKinds.discard(self._KIND)
        self._gameObject = None
        self._enteredAt = None
        return

    def update(self):
        vehState = ownVehicleState(self._gameObject)
        return vehState is not None and vehState.expiryKind() == self._KIND and self._isExpired(vehState)

    def _isExpired(self, vehState):
        duration = vehState.stateDuration
        return self._enteredAt is not None and duration > 0.0 and BigWorld.time() >= self._enteredAt + duration