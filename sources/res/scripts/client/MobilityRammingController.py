from __future__ import absolute_import, division
import typing, BigWorld
from constants import ARENA_PERIOD
from gui.shared.utils.decorators import ReprInjector
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.components.vehicle_prefabs import createMechanicPrefabSpawner
from vehicles.mechanics.common import IMechanicComponent
from vehicles.mechanics.generic_mechanics.mobility_ramming import createMobilityRammingMiscEvents
from vehicles.mechanics.mechanic_commands import createMechanicCommandsEvents, IMechanicCommandsComponent
from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand
from vehicles.mechanics.mechanic_helpers import getVehicleDescrMechanicParams
from vehicles.mechanics.mechanic_inputs import createMechanicSingleInput
from vehicles.mechanics.mechanic_states import IMechanicState, IMechanicStatesComponent, createMechanicStatesEvents
if typing.TYPE_CHECKING:
    from typing import Any, Optional
    from items.components.shared_components import MobilityRammingParams
    from Math import Vector3
    from vehicles.mechanics.generic_mechanics.mobility_ramming import IMobilityRammingEvents
    from vehicles.mechanics.mechanic_commands import IMechanicCommandsEvents
    from vehicles.mechanics.mechanic_states import IMechanicStatesEvents

@ReprInjector.simple('curEnergy', 'startTime', 'endTime', 'isActive', 'isDisabled', 'energySource')
class MobilityRammingState(typing.NamedTuple('MobilityRammingState', (
 (
  'curEnergy', float),
 (
  'startTime', float),
 (
  'endTime', float),
 (
  'isGainingActive', bool),
 (
  'isActive', bool),
 (
  'isDisabled', bool),
 (
  'energySource', int))), IMechanicState):

    @classmethod
    def fromComponentStatus(cls, status, abilityInfo):
        startTime = abilityInfo.timeInterval['startTime']
        isActive = bool(status.isActive)
        isDisabled = bool(abilityInfo.isDisabled)
        return cls(abilityInfo.curEnergy, startTime, abilityInfo.timeInterval['endTime'], not isActive and startTime > 0, isActive, isDisabled, abilityInfo.energySource)

    @property
    def energy(self):
        if self.startTime <= 0 or self.endTime <= self.startTime:
            return self.curEnergy
        remainingPart = max(0.0, self.endTime - BigWorld.serverTime()) / (self.endTime - self.startTime)
        if self.isActive:
            return min(1.0, remainingPart)
        return max(0.0, 1.0 - (1.0 - self.curEnergy) * remainingPart)

    @property
    def progress(self):
        return min(self.energy, 1.0)

    @property
    def timeLeft(self):
        return max(0.0, self.endTime - BigWorld.serverTime())

    def isTransition(self, other):
        return self.isGainingActive != other.isGainingActive or self.isActive != other.isActive or self.isDisabled != other.isDisabled or abs(self.curEnergy - other.curEnergy) > 0.01


@ReprInjector.withParent()
class MobilityRammingController(VehicleDynamicComponent, IMechanicComponent, IMechanicCommandsComponent, IMechanicStatesComponent):
    _INPUT_ACTION_NAME = 'ABILITY_0_INPUT_ACTION'
    _INPUT_PROFILE_NAME = 'ABILITY_0_INPUT_PROFILE'

    def __init__(self):
        super(MobilityRammingController, self).__init__()
        self.__commandsEvents = createMechanicCommandsEvents(self)
        self.__statesEvents = createMechanicStatesEvents(self)
        self.__miscEvents = createMobilityRammingMiscEvents()
        self.__mechanicPrefabSpawner = createMechanicPrefabSpawner(self.entity, self)
        self.__params = None
        self.__singleInput = None
        self._initComponent()
        return

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.MOBILITY_RAMMING

    @property
    def commandsEvents(self):
        return self.__commandsEvents

    @property
    def statesEvents(self):
        return self.__statesEvents

    @property
    def miscEvents(self):
        return self.__miscEvents

    def onRammed(self, ramPoint):
        self.__miscEvents.onRammed(ramPoint)

    def getMechanicState(self):
        return MobilityRammingState.fromComponentStatus(self.status, self.abilityInfo)

    def getComponentParams(self):
        return self.__params

    def tryActivate(self):
        self.__commandsEvents.processMechanicCommand(VehicleMechanicCommand.ACTIVATE)
        state = self.getMechanicState()
        if state.energy >= 1.0 and not state.isActive and not state.isDisabled and BigWorld.player().arena.period == ARENA_PERIOD.BATTLE:
            self.cell.tryActivate()

    def set_abilityInfo(self, *_):
        if not self.isPlayerVehicle(BigWorld.player()):
            self._updateComponentAppearance()

    def set_status(self, *_):
        self._updateComponentAppearance()

    def onDestroy(self):
        self.__commandsEvents.destroy()
        self.__statesEvents.destroy()
        self.__miscEvents.destroy()
        self.__singleInput = None
        super(MobilityRammingController, self).onDestroy()
        return

    def _onAvatarReady(self, player):
        super(MobilityRammingController, self)._onAvatarReady(player)
        if self.__singleInput is None:
            self.__singleInput = createMechanicSingleInput(self, profileName=self._INPUT_PROFILE_NAME, actionName=self._INPUT_ACTION_NAME, inputCallback=self.tryActivate)
        return

    def _onAppearanceReady(self):
        super(MobilityRammingController, self)._onAppearanceReady()
        self.__statesEvents.processStatePrepared()

    def _onComponentAppearanceUpdate(self, **kwargs):
        super(MobilityRammingController, self)._onComponentAppearanceUpdate(**kwargs)
        self.__statesEvents.updateMechanicState(self.getMechanicState())

    def _collectComponentParams(self, typeDescriptor):
        super(MobilityRammingController, self)._collectComponentParams(typeDescriptor)
        self.__params = getVehicleDescrMechanicParams(typeDescriptor, self.vehicleMechanicKey)