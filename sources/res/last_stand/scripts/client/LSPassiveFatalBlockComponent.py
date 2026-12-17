from __future__ import absolute_import
from last_stand.ls_role_passive_live_component import LSRolePassiveLiveComponent

class LSPassiveFatalBlockComponent(LSRolePassiveLiveComponent):

    def set_blocksLeft(self, _):
        self.onStatusChanged(self.blocksLeft)

    def _onAvatarReady(self):
        super(LSPassiveFatalBlockComponent, self)._onAvatarReady()
        self.onStatusChanged(self.blocksLeft)