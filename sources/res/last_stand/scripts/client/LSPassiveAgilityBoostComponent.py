from __future__ import absolute_import
from last_stand.ls_role_passive_live_component import LSRolePassiveLiveComponent

class LSPassiveAgilityBoostComponent(LSRolePassiveLiveComponent):

    def set_isBoosting(self, _):
        self.onStatusChanged(self.isBoosting)

    def _onAvatarReady(self):
        super(LSPassiveAgilityBoostComponent, self)._onAvatarReady()
        self.onStatusChanged(self.isBoosting)