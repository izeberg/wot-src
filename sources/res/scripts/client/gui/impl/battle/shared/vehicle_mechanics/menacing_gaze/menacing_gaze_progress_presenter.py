from __future__ import absolute_import
import typing, BigWorld
from constants import MENACING_GAZE_MARK_STATE, UNKNOWN_VEHICLE_ID
from events_containers.common.containers import IClientEventsContainerListener
from events_containers.components.life_cycle import IComponentLifeCycleListenerLogic
from events_handler import eventHandler, subscribeToEvents, unsubscribeFromEvents
from gui.impl.gen.view_models.views.battle.vehicle_mechanics.menacing_gaze.menacing_gaze_buff_model import BuffName, MenacingGazeBuffModel
from gui.impl.gen.view_models.views.battle.vehicle_mechanics.menacing_gaze.menacing_gaze_progress_model import MarkState, MenacingGazeProgressModel
from gui.impl.pub.view_component import ViewComponent
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_life_cycle_updater import VehicleMechanicLifeCycleUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdatersCollection
from helpers import dependency
from helpers.time_utils import secondsToMS
from math_common import round_py2_style_int
from skeletons.gui.battle_session import IBattleSessionProvider
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from MenacingGazeController import MenacingGazeMarkState, MenacingGazeState
MenacingGazeBuff = typing.NamedTuple('MenacingGazeBuff', [('name', BuffName), ('value', int)])
NO_BUFFS = ()

class MenacingGazeProgressPresenter(ViewComponent, IClientEventsContainerListener, IMechanicStatesListenerLogic, IComponentLifeCycleListenerLogic):
    _VEHICLE_MECHANIC = VehicleMechanicKeys.MENACING_GAZE
    _UI_STATES = {MENACING_GAZE_MARK_STATE.NOT_MARKED: MarkState.NOT_MARKED, 
       MENACING_GAZE_MARK_STATE.INCREASE: MarkState.INCREASE, 
       MENACING_GAZE_MARK_STATE.DECREASE_DELAY: MarkState.DECREASE_DELAY, 
       MENACING_GAZE_MARK_STATE.DECREASE: MarkState.DECREASE, 
       MENACING_GAZE_MARK_STATE.FULL: MarkState.FULL}
    _TIMED_STATES = (
     MENACING_GAZE_MARK_STATE.INCREASE,
     MENACING_GAZE_MARK_STATE.DECREASE_DELAY,
     MENACING_GAZE_MARK_STATE.DECREASE)
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(MenacingGazeProgressPresenter, self).__init__(model=MenacingGazeProgressModel)
        self.__updaters = ViewUpdatersCollection()
        self.__mechanicsParams = None
        self.__curMark = None
        return

    @property
    def viewModel(self):
        return super(MenacingGazeProgressPresenter, self).getViewModel()

    def subscribeTo(self, events, raiseException=False):
        subscribeToEvents(self, events, raiseException=raiseException)

    def unsubscribeFrom(self, events):
        unsubscribeFromEvents(self, events)

    def lateSubscribeTo(self, events):
        if events is not None:
            events.lateSubscribe(self)
        return

    @eventHandler
    def onEventsContainerDestroy(self, events):
        unsubscribeFromEvents(self, events)

    @eventHandler
    def onStatePrepared(self, state):
        self.__updateMark(state.mark)

    @eventHandler
    def onStateTransition(self, prevState, newState):
        self.__updateMark(newState.mark)

    @eventHandler
    def onComponentParamsCollected(self, params):
        self.__mechanicsParams = params

    def _getEvents(self):
        events = []
        ammoCtrl = self.__sessionProvider.shared.ammo
        if ammoCtrl is not None:
            events.extend((
             (
              ammoCtrl.onShellsUpdated, self.__updateBuffs),
             (
              ammoCtrl.onCurrentShellChanged, self.__updateBuffs),
             (
              ammoCtrl.onCurrentShellReset, self.__updateBuffs)))
        return tuple(events)

    def __updateBuffs(self, *_):
        if self.__curMark is None:
            return
        else:
            with self.viewModel as (model):
                self.__fillMarkBuffs(model, self.__curMark)
            return

    def _initialize(self, *args, **kwargs):
        super(MenacingGazeProgressPresenter, self)._initialize(*args, **kwargs)
        self.__updaters.initialize([
         VehicleMechanicLifeCycleUpdater(self._VEHICLE_MECHANIC, self),
         VehicleMechanicStatesUpdater(self._VEHICLE_MECHANIC, self)])

    def _finalize(self):
        self.__updaters.finalize()
        self.__updaters.destroy()
        super(MenacingGazeProgressPresenter, self)._finalize()

    def __updateMark(self, mark):
        if self.__mechanicsParams is None:
            return
        else:
            progress = mark.progress
            stagesTotal = self.__mechanicsParams.getStageMax()
            state = self._UI_STATES.get(mark.stateID, MarkState.NOT_MARKED)
            with self.viewModel as (model):
                model.setState(state)
                model.setStage(mark.stage)
                model.setStagesTotal(stagesTotal)
                model.setTargetId(UNKNOWN_VEHICLE_ID if state == MarkState.NOT_MARKED else mark.targetID)
                model.setProgress(progress)
                self.__fillTimer(model, mark)
                self.__fillMarkBuffs(model, mark)
            self.__curMark = mark
            return

    def __fillTimer(self, model, mark):
        timer = model.timer
        if mark.stateID not in self._TIMED_STATES or mark.endTime <= 0.0:
            timer.setDuration(0.0)
        else:
            elapsed = max(0.0, mark.baseTime - (mark.endTime - BigWorld.serverTime()))
            timer.setDuration(secondsToMS(mark.baseTime))
            timer.setElapsed(secondsToMS(elapsed))
            timer.setStartTimestamp(int(secondsToMS(BigWorld.time() - elapsed)))

    def __fillMarkBuffs(self, model, mark):
        buffsArray = model.getBuffs()
        buffsArray.clear()
        for buff in self.__calcMarkBuffs(mark):
            buffModel = MenacingGazeBuffModel()
            buffModel.setName(buff.name)
            buffModel.setValue(buff.value)
            buffsArray.addViewModel(buffModel)

        buffsArray.invalidate()

    def __calcMarkBuffs(self, mark):
        if not self.__mechanicsParams:
            return NO_BUFFS
        else:
            stageParams = self.__mechanicsParams.getStageByID(mark.stage)
            ammoCtrl = self.__sessionProvider.shared.ammo
            if stageParams is None or ammoCtrl is None:
                return NO_BUFFS
            shellCD = ammoCtrl.getCurrentShellCD()
            gunSettings = ammoCtrl.getGunSettings()
            if shellCD is None or gunSettings is None:
                return NO_BUFFS
            damage = gunSettings.getShellDescriptor(shellCD).armorDamage[0] * stageParams.damageFactor
            return (
             MenacingGazeBuff(BuffName.DAMAGE, round_py2_style_int(damage)),)