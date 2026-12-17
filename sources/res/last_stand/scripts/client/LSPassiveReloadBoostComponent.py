from __future__ import absolute_import
from last_stand.ls_role_passive_live_component import LSRolePassiveLiveComponent

class LSPassiveReloadBoostComponent(LSRolePassiveLiveComponent):

    def set_isBoostReady(self, _):
        self.onStatusChanged(self.isBoostReady)

    def _onAvatarReady(self):
        super(LSPassiveReloadBoostComponent, self)._onAvatarReady()
        self.onStatusChanged(self.isBoostReady)