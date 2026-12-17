from __future__ import absolute_import
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, List, Optional

class ILSRolePassivesData(object):

    def isRolePassivesEnabled(self):
        raise NotImplementedError

    def hasRolePassive(self, vehicle):
        raise NotImplementedError

    def getPassiveViews(self, vehicle):
        raise NotImplementedError

    def getPassiveView(self, vehicle, group):
        raise NotImplementedError

    def getPassiveStatus(self, vehicle, group):
        raise NotImplementedError