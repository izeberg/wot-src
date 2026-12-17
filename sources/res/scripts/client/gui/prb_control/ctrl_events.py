from events_containers.common.containers import ClientEventsContainer

class _PrbCtrlEvents(ClientEventsContainer):

    def __init__(self):
        super(_PrbCtrlEvents, self).__init__()
        self.onLegacyIntroModeJoined = self._createEvent()
        self.onLegacyIntroModeLeft = self._createEvent()
        self.onLegacyInited = self._createEvent()
        self.onUnitIntroModeJoined = self._createEvent()
        self.onUnitIntroModeLeft = self._createEvent()
        self.onUnitBrowserModeLeft = self._createEvent()
        self.onPreQueueJoined = self._createEvent()
        self.onPreQueueJoinFailure = self._createEvent()
        self.onUnitCreationFailure = self._createEvent()
        self.onPreQueueLeft = self._createEvent()
        self.onVehicleClientStateChanged = self._createEvent()


g_prbCtrlEvents = _PrbCtrlEvents()