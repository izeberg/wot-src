from __future__ import absolute_import
from hot_n_cold_constants import COLD_LEVEL
HOT_ENTRY_CUE = 'ev_fep_hc_hot_st_1'
MAX_LEVEL_CUE = 'ev_fep_hc_hot_max'
COLD_RETURN_CUE = 'ev_fep_hc_hot_off'

def pickStateCue(previousLevel, newLevel, maxLevel, hasDeadline=True):
    if newLevel == previousLevel:
        return
    else:
        if newLevel == COLD_LEVEL:
            return COLD_RETURN_CUE
        if newLevel >= maxLevel:
            if previousLevel < maxLevel:
                return MAX_LEVEL_CUE
            return
        if previousLevel == COLD_LEVEL:
            if hasDeadline:
                return HOT_ENTRY_CUE
            return
        return