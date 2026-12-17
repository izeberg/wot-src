from __future__ import absolute_import
from last_stand.ls_role_passive_live_component import LSRolePassiveLiveComponent

class LSPassivePrecisionRewardComponent(LSRolePassiveLiveComponent):

    def set_isCharged(self, isCharged):
        self.onStatusChanged(self.isCharged)

    def _onAvatarReady(self):
        super(LSPassivePrecisionRewardComponent, self)._onAvatarReady()
        self.onStatusChanged(self.isCharged)