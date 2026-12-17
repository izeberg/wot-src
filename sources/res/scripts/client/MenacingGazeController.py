from __future__ import absolute_import, division
import typing, BigWorld
from cgf_components_common.vehicle_mechanics.menacing_gaze import MenacingGazeControllerDescriptor
from cgf_script.registration import registerReplicableComponent
from constants import MENACING_GAZE_MARK_STATE, PHASED_MECHANIC_STATE, UNKNOWN_VEHICLE_ID, IS_CLIENT
from events_handler import eventHandler
from gui.shared.utils.decorators import ReprInjector
from items.vehicle_mechanics_types import VehicleMechanicKeys
from shared_utils import skipInEditor
from vehicles.components.component_wrappers import ifPlayerVehicle
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.entities import AimedTargetSource
from vehicles.mechanics.common import IMechanicComponent
from vehicles.mechanics.mechanic_commands import createMechanicCommandsEvents, IMechanicCommandsComponent
from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand
from vehicles.mechanics.mechanic_helpers import getVehicleDescrMechanicParams
from vehicles.mechanics.mechanic_states import IMechanicState, IMechanicStatesComponent
from wotdecorators import noexcept
if IS_CLIENT:
    import Vehicle
    from vehicles.mechanics.generic_mechanics.menacing_gaze import createMenacingGazeStatesEvents
    from vehicles.mechanics.mechanic_inputs import createMechanicSingleInput
    from items.vehicle_mechanics_types import VehicleMechanicKey
if typing.TYPE_CHECKING:
    from typing import Any, Optional
    from items.components.shared_components import MenacingGazeParams

def _calcTimeLeft(endTime):
    return max(0.0, endTime - BigWorld.serverTime())


def _calcProgress(baseTime, timeLeft):
    if baseTime <= 0.0:
        return 1.0
    return max(0.0, min(1.0, 1.0 - timeLeft / baseTime))


_STAGE_PROGRESS_SNAPSHOT_STATES = (
 MENACING_GAZE_MARK_STATE.DECREASE_DELAY, MENACING_GAZE_MARK_STATE.FULL)

@ReprInjector.simple('stateID', 'targetID', 'stage', 'baseTime', 'endTime', 'stageProgressSnapshot', 'maxDecreaseTime')
class MenacingGazeMarkState(typing.NamedTuple('MenacingGazeMarkState', (
 (
  'stateID', int),
 (
  'targetID', int),
 (
  'stage', int),
 (
  'baseTime', float),
 (
  'endTime', float),
 (
  'stageProgressSnapshot', float),
 (
  'maxDecreaseTime', int))), IMechanicState):

    @classmethod
    def fromMarkInfo(cls, markInfo, params):
        if markInfo is None:
            return _DEFAULT_MARK_STATE
        else:
            return cls(markInfo.stateID, markInfo.targetID, markInfo.stage, markInfo.baseTime, markInfo.endTime, markInfo.stageProgressSnapshot, params.maxDecreaseTime)

    @property
    def stageTimeLeft(self):
        return _calcTimeLeft(self.endTime)

    @property
    def progress(self):
        if self.stateID in _STAGE_PROGRESS_SNAPSHOT_STATES:
            return self.stageProgressSnapshot
        if self.stateID == MENACING_GAZE_MARK_STATE.INCREASE:
            return _calcProgress(self.baseTime, self.stageTimeLeft)
        if self.stateID == MENACING_GAZE_MARK_STATE.DECREASE:
            return 1.0 - _calcProgress(self.baseTime, self.stageTimeLeft)
        return 0.0

    @property
    def markExpiryLeft(self):
        if self.stateID == MENACING_GAZE_MARK_STATE.DECREASE:
            return min(self.maxDecreaseTime, self.baseTime * max(0, self.stage - 1) + self.stageTimeLeft)
        if self.stateID == MENACING_GAZE_MARK_STATE.NOT_MARKED:
            return 0.0
        return -1.0

    @property
    def isFocused(self):
        return self.stateID in (MENACING_GAZE_MARK_STATE.INCREASE, MENACING_GAZE_MARK_STATE.FULL)

    def isTransition(self, other):
        return self.stateID != other.stateID or self.targetID != other.targetID or self.stage != other.stage


@ReprInjector.simple('state', 'baseTime', 'endTime', 'aimedTargetID', 'mark')
class MenacingGazeState(typing.NamedTuple('MenacingGazeState', (
 (
  'state', int),
 (
  'baseTime', float),
 (
  'endTime', float),
 (
  'aimedTargetID', int),
 (
  'mark', MenacingGazeMarkState))), IMechanicState):

    @classmethod
    def fromComponentState(cls, abilityStatus, markState, aimedTargetID):
        if abilityStatus is None:
            return cls(PHASED_MECHANIC_STATE.NOT_RUNNING, 0.0, 0.0, aimedTargetID, markState)
        else:
            return cls(abilityStatus.status, abilityStatus.baseTime, abilityStatus.endTime, aimedTargetID, markState)

    @property
    def isReady(self):
        return self.state == PHASED_MECHANIC_STATE.READY and self.aimedTargetID not in (UNKNOWN_VEHICLE_ID, self.mark.targetID)

    @property
    def cooldownLeft(self):
        return _calcTimeLeft(self.endTime)

    @property
    def cooldownProgress(self):
        return _calcProgress(self.baseTime, self.cooldownLeft)

    def isTransition(self, other):
        return self.state != other.state or self.isReady != other.isReady or self.mark.isTransition(other.mark)


_DEFAULT_MARK_STATE = MenacingGazeMarkState(MENACING_GAZE_MARK_STATE.NOT_MARKED, UNKNOWN_VEHICLE_ID, 0, 0.0, 0.0, -1.0, 0)

@ReprInjector.withParent()
@registerReplicableComponent
class MenacingGazeController(VehicleDynamicComponent, MenacingGazeControllerDescriptor, IMechanicComponent, IMechanicCommandsComponent, IMechanicStatesComponent):
    _INPUT_PROFILE_NAME = 'ABILITY_0_INPUT_PROFILE'
    _INPUT_ACTION_NAME = 'ABILITY_0_INPUT_ACTION'

    @skipInEditor
    def __init__(self):
        super(MenacingGazeController, self).__init__()
        self.__params = None
        self.__singleInput = None
        self.__targetIDsBySource = {}
        self.__aimedTargetID = UNKNOWN_VEHICLE_ID
        self.__commandsEvents = createMechanicCommandsEvents(self)
        self.__statesEvents = createMenacingGazeStatesEvents(self)
        self._initComponent()
        return

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.MENACING_GAZE

    @property
    def commandsEvents(self):
        return self.__commandsEvents

    @property
    def statesEvents(self):
        return self.__statesEvents

    def getComponentParams(self):
        return self.__params

    def getMechanicState(self):
        markState = MenacingGazeMarkState.fromMarkInfo(self.markInfo, self.__params)
        mState = MenacingGazeState.fromComponentState(self.stateStatus, markState, self.__aimedTargetID)
        return mState

    @ifPlayerVehicle
    def tryActivate(self, _):
        self.__commandsEvents.processMechanicCommand(VehicleMechanicCommand.ACTIVATE)
        state = self.getMechanicState()
        if state.state != PHASED_MECHANIC_STATE.READY:
            return
        targetID = self.__aimedTargetID
        if targetID in (UNKNOWN_VEHICLE_ID, state.mark.targetID):
            return
        self.cell.tryActivate(targetID)

    @eventHandler
    def onPlayerTargetFocus(self, entity, source):
        if isinstance(entity, Vehicle.Vehicle) and entity.isAlive() and not entity.isPlayerTeam:
            self.__targetIDsBySource[source] = entity.id
            self.__invalidateAimedTarget()

    @eventHandler
    def onPlayerTargetBlur(self, _, source):
        if self.__targetIDsBySource.get(source, UNKNOWN_VEHICLE_ID) == UNKNOWN_VEHICLE_ID:
            return
        self.__targetIDsBySource[source] = UNKNOWN_VEHICLE_ID
        self.__invalidateAimedTarget()

    def __invalidateAimedTarget(self):
        for source in (AimedTargetSource.CAMERA, AimedTargetSource.MARKER):
            targetID = self.__targetIDsBySource.get(source, UNKNOWN_VEHICLE_ID)
            if targetID != UNKNOWN_VEHICLE_ID:
                break

        if self.__aimedTargetID == targetID:
            return
        self.__aimedTargetID = targetID
        self._updateComponentAppearance()

    @noexcept
    def set_stateStatus(self, _=None):
        self._updateComponentAppearance()

    @noexcept
    def set_markInfo(self, _=None):
        self._updateComponentAppearance()

    def onDestroy(self):
        self.__singleInput = None
        self.__commandsEvents.destroy()
        self.__statesEvents.destroy()
        self.__params = None
        super(MenacingGazeController, self).onDestroy()
        return

    def _onAvatarReady(self, player):
        super(MenacingGazeController, self)._onAvatarReady(player)
        if self.__singleInput is None:
            self.__singleInput = createMechanicSingleInput(self, profileName=self._INPUT_PROFILE_NAME, actionName=self._INPUT_ACTION_NAME, inputCallback=self.tryActivate)
        return

    def _onAppearanceReady(self):
        super(MenacingGazeController, self)._onAppearanceReady()
        self.__statesEvents.processStatePrepared()

    def _onComponentAppearanceUpdate(self, **kwargs):
        super(MenacingGazeController, self)._onComponentAppearanceUpdate(**kwargs)
        self.__statesEvents.updateMechanicState(self.getMechanicState())

    def _collectComponentParams(self, typeDescriptor):
        super(MenacingGazeController, self)._collectComponentParams(typeDescriptor)
        self.__params = getVehicleDescrMechanicParams(typeDescriptor, self.vehicleMechanicKey)