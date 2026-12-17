from events_containers.common.containers import ClientEventsContainer

class _WGNCEvents(ClientEventsContainer):

    def __init__(self):
        super(_WGNCEvents, self).__init__()
        self.onItemShowByDefault = self._createEvent()
        self.onItemShowByAction = self._createEvent()
        self.onItemUpdatedByAction = self._createEvent()
        self.onProxyDataItemShowByDefault = self._createEvent()
        self.onItemActionFired = self._createEvent()


g_wgncEvents = _WGNCEvents()