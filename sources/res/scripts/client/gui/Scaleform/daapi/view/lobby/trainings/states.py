from __future__ import absolute_import
import typing
from gui.impl import backport
from gui.impl.gen.resources import R
from gui.lobby_state_machine.states import SubScopeSubLayerState, SFViewLobbyState, LobbyStateDescription
from gui.prb_control import prbDispatcherProperty
from gui.prb_control.entities.base.ctx import PrbAction
from gui.Scaleform.framework.entities.View import ViewKey
from gui.Scaleform.genConsts.PREBATTLE_ALIASES import PREBATTLE_ALIASES
if typing.TYPE_CHECKING:
    from gui.prb_control import _PreBattleDispatcher

def registerStates(machine):
    machine.addState(TrainingListState())
    machine.addState(TrainingRoomState())


def registerTransitions(machine):
    machine.addNavigationTransitionFromParent(machine.getStateByCls(TrainingListState))
    machine.addNavigationTransitionFromParent(machine.getStateByCls(TrainingRoomState))


@SubScopeSubLayerState.parentOf
class TrainingListState(SFViewLobbyState):
    STATE_ID = PREBATTLE_ALIASES.TRAINING_LIST_VIEW_PY
    VIEW_KEY = ViewKey(PREBATTLE_ALIASES.TRAINING_LIST_VIEW_PY)

    def getNavigationDescription(self):
        return LobbyStateDescription(backport.text(R.strings.menu.training.listTitle()))


@SubScopeSubLayerState.parentOf
class TrainingRoomState(SFViewLobbyState):
    STATE_ID = PREBATTLE_ALIASES.TRAINING_ROOM_VIEW_PY
    VIEW_KEY = ViewKey(PREBATTLE_ALIASES.TRAINING_ROOM_VIEW_PY)

    @prbDispatcherProperty
    def prbDispatcher(self):
        return

    def getNavigationDescription(self):
        return LobbyStateDescription(backport.text(R.strings.pages.titles.trainingRoom()))

    def _onEntered(self, event):
        if self.prbDispatcher is not None:
            action = PrbAction('', extData={'setReady': True, 'isInRoom': True})
            self.prbDispatcher.doAction(action)
        super(TrainingRoomState, self)._onEntered(event)
        return