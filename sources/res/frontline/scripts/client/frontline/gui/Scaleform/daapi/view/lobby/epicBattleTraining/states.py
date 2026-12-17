from __future__ import absolute_import
import typing
from gui.Scaleform.framework.entities.View import ViewKey
from gui.Scaleform.genConsts.PREBATTLE_ALIASES import PREBATTLE_ALIASES
from gui.impl import backport
from gui.impl.gen.resources import R
from gui.lobby_state_machine.states import SubScopeSubLayerState, SFViewLobbyState, LobbyStateDescription
from gui.prb_control import prbDispatcherProperty
from gui.prb_control.entities.base.ctx import PrbAction
if typing.TYPE_CHECKING:
    from gui.prb_control import _PreBattleDispatcher

def registerStates(machine):
    machine.addState(EpicTrainingListState())
    machine.addState(EpicTrainingRoomState())


def registerTransitions(machine):
    machine.addNavigationTransitionFromParent(machine.getStateByCls(EpicTrainingListState))
    machine.addNavigationTransitionFromParent(machine.getStateByCls(EpicTrainingRoomState))


@SubScopeSubLayerState.parentOf
class EpicTrainingListState(SFViewLobbyState):
    STATE_ID = PREBATTLE_ALIASES.EPICBATTLE_LIST_VIEW_PY
    VIEW_KEY = ViewKey(PREBATTLE_ALIASES.EPICBATTLE_LIST_VIEW_PY)

    def getNavigationDescription(self):
        return LobbyStateDescription(backport.text(R.strings.menu.headerButtons.battle.types.epicTraining()))


@SubScopeSubLayerState.parentOf
class EpicTrainingRoomState(SFViewLobbyState):
    STATE_ID = PREBATTLE_ALIASES.EPIC_TRAINING_ROOM_VIEW_PY
    VIEW_KEY = ViewKey(PREBATTLE_ALIASES.EPIC_TRAINING_ROOM_VIEW_PY)

    def getNavigationDescription(self):
        return LobbyStateDescription(backport.text(R.strings.menu.headerButtons.battle.types.epicTraining()))

    @prbDispatcherProperty
    def prbDispatcher(self):
        return

    def _onEntered(self, event):
        if self.prbDispatcher is not None:
            action = PrbAction('', extData={'setReady': True, 'isInRoom': True})
            self.prbDispatcher.doAction(action)
        super(EpicTrainingRoomState, self)._onEntered(event)
        return