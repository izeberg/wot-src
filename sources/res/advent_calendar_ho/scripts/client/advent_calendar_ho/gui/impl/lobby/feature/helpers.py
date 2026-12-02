from __future__ import absolute_import
from helpers import dependency
from holiday_ops.skeletons.game_control import IHolidayOpsController

@dependency.replace_none_kwargs(hoCtrl=IHolidayOpsController)
def isHolidayOpsActive(hoCtrl=None):
    return hoCtrl.isEnabled() or hoCtrl.isSuspended()