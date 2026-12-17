from __future__ import absolute_import
from hot_n_cold_common.cgf_components import EXPIRY_TO_COLD
from hot_n_cold_common.cgf_state_machine.transitions import _TimedExpiryTransition

class HotNColdExpiryTransition(_TimedExpiryTransition):
    _KIND = EXPIRY_TO_COLD

    @classmethod
    def transitionDisplayName(cls):
        return 'Hot & Cold: State Expired'