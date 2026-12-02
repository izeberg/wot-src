from __future__ import absolute_import
from enum import Enum
from holiday_ops.gui.ho_constants import EnvironmentState
FEATURE = 'holiday_ops_2027'

class HOObjects(str, Enum):
    TOWER = 'tower'


class HOLogActions(str, Enum):
    CLICK = 'click'


class HOEnvironmentStates(str, Enum):
    DAY = 'day'
    NIGHT = 'night'


class HOParentScreens(str, Enum):
    HANGAR = 'hangar'


ENVIRONMENT_STATE_MAPPING = {EnvironmentState.DAY: HOEnvironmentStates.DAY, 
   EnvironmentState.NIGHT: HOEnvironmentStates.NIGHT}