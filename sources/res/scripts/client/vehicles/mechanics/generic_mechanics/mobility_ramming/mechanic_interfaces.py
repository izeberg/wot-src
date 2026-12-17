from __future__ import absolute_import
import typing
from events_containers.common.containers import IClientEventsContainer
if typing.TYPE_CHECKING:
    from Math import Vector3

class IMobilityRammingEventsLogic(object):
    onRammed = None


class IMobilityRammingListenerLogic(object):

    def onRammed(self, ramPoint):
        pass


class IMobilityRammingEvents(IClientEventsContainer, IMobilityRammingEventsLogic):
    pass