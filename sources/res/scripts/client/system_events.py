from __future__ import absolute_import
from events_containers.common.containers import ClientEventsContainer

class SystemEvents(ClientEventsContainer):

    def __init__(self):
        super(SystemEvents, self).__init__()
        self.onBeforeSend = self._createEvent()
        self.onDependencyConfigReady = self._createEvent()
        self.onDependenciesReady = self._createEvent()
        self.onFestivityConfigReady = self._createEvent()


g_systemEvents = SystemEvents()