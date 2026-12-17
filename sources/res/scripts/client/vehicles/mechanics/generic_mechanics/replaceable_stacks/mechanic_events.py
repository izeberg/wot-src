from __future__ import absolute_import
import typing
from constants import SERVER_TICK_LENGTH
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.generic_mechanics.replaceable_stacks.mechanic_interfaces import IReplaceableStacksEventsLogic
from vehicles.mechanics.mechanic_states import MechanicStatesEvents
if typing.TYPE_CHECKING:
    from ReplaceableStacksController import ReplaceableStacksState
    from vehicles.mechanics.mechanic_states.mechanic_interfaces import IMechanicStatesComponent

class ReplaceableStacksStatesEvents(MechanicStatesEvents, IReplaceableStacksEventsLogic):

    def __init__(self, component, tickInterval):
        super(ReplaceableStacksStatesEvents, self).__init__(component, tickInterval)
        self.onStacksCapHit = self._createEvent()

    def updateMechanicState(self, state):
        if not self._isStateTransition(self._mechanicState, state):
            self.onStacksCapHit(state)
        super(ReplaceableStacksStatesEvents, self).updateMechanicState(state)


@activateEventsContainer()
def createReplaceableStacksStatesEvents(component, tickInterval=SERVER_TICK_LENGTH, **_):
    return ReplaceableStacksStatesEvents(component, tickInterval)