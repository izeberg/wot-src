from __future__ import absolute_import
from events_containers.common.containers import ClientEventsContainer
from vehicles.mechanics.generic_mechanics.mobility_ramming.mechanic_interfaces import IMobilityRammingEventsLogic

class MobilityRammingMiscEvents(ClientEventsContainer, IMobilityRammingEventsLogic):

    def __init__(self):
        super(MobilityRammingMiscEvents, self).__init__()
        self.onRammed = self._createEvent()