from __future__ import absolute_import
import typing
from events_containers.common.containers import IClientEventsContainer
from gui.battle_control.controllers.interfaces import IBattleController
if typing.TYPE_CHECKING:
    from Event import Event, LateEvent
    from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_models import AimedTargetInfo

class IAimedTargetController(IClientEventsContainer, IBattleController):
    onStartControl = None
    onStopControl = None
    onAimedTargetUpdated = None

    def getAimedTargetInfo(self):
        raise NotImplementedError


class IAimedTargetListener(object):

    def onStartControl(self):
        pass

    def onStopControl(self):
        pass

    def onAimedTargetUpdated(self, aimedTargetInfo):
        pass