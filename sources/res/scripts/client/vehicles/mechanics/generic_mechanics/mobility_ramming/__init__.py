from __future__ import absolute_import
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.generic_mechanics.mobility_ramming.mechanic_interfaces import IMobilityRammingListenerLogic, IMobilityRammingEvents
from vehicles.mechanics.generic_mechanics.mobility_ramming.mechanic_events import MobilityRammingMiscEvents
__all__ = ('IMobilityRammingListenerLogic', 'IMobilityRammingEvents', 'createMobilityRammingMiscEvents')

@activateEventsContainer()
def createMobilityRammingMiscEvents():
    return MobilityRammingMiscEvents()