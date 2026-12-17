from __future__ import absolute_import
from hot_n_cold_common.cgf_components import EXPIRY_IN_HEAT_LOCK
from hot_n_cold_common.cgf_state_machine.transitions import _TimedExpiryTransition

class HotNColdHeatLockExpiryTransition(_TimedExpiryTransition):
    _KIND = EXPIRY_IN_HEAT_LOCK

    @classmethod
    def transitionDisplayName(cls):
        return 'Hot & Cold: State Expired in Heat Lock'