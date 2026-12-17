from __future__ import absolute_import
import typing
from cgf_state_machine.transitions_base import TransitionBase
from hot_n_cold_common.cgf_state_machine.transitions import ownVehicleState
if typing.TYPE_CHECKING:
    import CGF

class HotNColdHeatLockTransition(TransitionBase):

    def __init__(self):
        super(HotNColdHeatLockTransition, self).__init__()
        self._gameObject = None
        return

    @classmethod
    def transitionDisplayName(cls):
        return 'Hot & Cold: Heat Lock'

    def activate(self, gameObject):
        self._gameObject = gameObject

    def deactivate(self):
        self._gameObject = None
        return

    def update(self):
        vehState = ownVehicleState(self._gameObject)
        return vehState is not None and vehState.isHeatLocked