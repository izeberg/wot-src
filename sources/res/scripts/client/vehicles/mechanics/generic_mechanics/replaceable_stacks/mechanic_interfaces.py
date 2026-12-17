from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from ReplaceableStacksController import ReplaceableStacksState

class IReplaceableStacksEventsLogic(object):
    onStacksCapHit = None


class IReplaceableStacksListenerLogic(object):

    def onStacksCapHit(self, state):
        pass