from __future__ import absolute_import
from Event import Event
from script_component.DynamicScriptComponent import DynamicScriptComponent

class LSRolePassiveLiveComponent(DynamicScriptComponent):

    def __init__(self):
        super(LSRolePassiveLiveComponent, self).__init__()
        self.onStatusChanged = Event()

    def onDestroy(self):
        self.onStatusChanged.clear()
        super(LSRolePassiveLiveComponent, self).onDestroy()