from __future__ import absolute_import
import typing
from constants import SERVER_TICK_LENGTH
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.mechanics.generic_mechanics.menacing_gaze.mechanic_events import MenacingGazeStatesEvents
if typing.TYPE_CHECKING:
    from vehicles.mechanics.mechanic_states import IMechanicStatesComponent
__all__ = ('MenacingGazeStatesEvents', 'createMenacingGazeStatesEvents')

@activateEventsContainer()
def createMenacingGazeStatesEvents(component, tickInterval=SERVER_TICK_LENGTH, **_):
    return MenacingGazeStatesEvents(component, tickInterval)