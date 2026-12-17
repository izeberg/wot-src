from __future__ import absolute_import
import typing
from CgfStateMachine import StateMachineComponent
from Event import Event, EventManager
from cgf_client_common.entity_dyn_components import ReplicableDynamicScriptComponent
from cgf_script.registration import registerReplicableComponent
if typing.TYPE_CHECKING:
    from typing import Optional
    import CGF
    from Vehicle import Vehicle

@registerReplicableComponent
class HotNColdBattleStateComponent(ReplicableDynamicScriptComponent):
    category = 'Hot & Cold'
    editorTitle = 'Hot & Cold Battle State'

    def __init__(self):
        super(HotNColdBattleStateComponent, self).__init__()
        self.__copyRoot = None
        self.__eventsManager = EventManager()
        self.onStateInfoChanged = Event(self.__eventsManager)
        self.onLifestealInfoChanged = Event(self.__eventsManager)
        return

    def attachCopy(self, root):
        self.__copyRoot = root
        self.__writeCopyState()

    def onLeaveWorld(self):
        self.onDestroy()

    def onDestroy(self):
        self.__copyRoot = None
        self.__eventsManager.clear()
        return

    def set_stateInfo(self, _previous):
        self.__writeCopyState()
        self.onStateInfoChanged(self)

    def set_lifestealInfo(self, _previous):
        self.onLifestealInfoChanged(self)

    def __writeCopyState(self):
        root = self.__copyRoot
        if root is None or not root.valid:
            return
        stateMachine = root.findWrite(StateMachineComponent)
        if stateMachine is not None:
            stateMachine.replicatedActiveStateIndex = self.stateInfo['level']
        return


def findBattleStateComponent(vehicle):
    for component in vehicle.dynamicComponents.values():
        if isinstance(component, HotNColdBattleStateComponent):
            return component

    return