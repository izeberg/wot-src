from __future__ import absolute_import
import CGF
from CgfStateMachine import StateMachineComponent
from HotNColdBattleStateComponent import HotNColdBattleStateComponent

class HotNColdStateMirrorSystem(CGF.System):
    CopyActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRw(StateMachineComponent), CGF.ReactRo(HotNColdBattleStateComponent))
    Reactions = CGF.Reactions(CopyActivated)

    def update(self):
        for go, _stateMachine, battleState in self.reaction(self.CopyActivated):
            battleState.attachCopy(go)