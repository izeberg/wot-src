from __future__ import absolute_import
import typing
from events_handler import eventHandler
from gui.shared.utils.decorators import ReprInjector
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.components.vehicle_prefabs import createMechanicPrefabSpawner
from vehicles.mechanics.common import IMechanicComponent
from vehicles.mechanics.generic_mechanics.replaceable_stacks import createReplaceableStacksStatesEvents
from vehicles.mechanics.generic_mechanics.replaceable_stacks.mechanic_models import ReplaceableStacksAmmoState
from vehicles.mechanics.mechanic_helpers import getVehicleDescrMechanicParams
from vehicles.mechanics.mechanic_states import IMechanicState, IMechanicStatesComponent
if typing.TYPE_CHECKING:
    from typing import Any
    from items.components.shared_components import ReplaceableStacksParams
    from items.vehicle_mechanics_types import VehicleMechanicKey
    from vehicles.mechanics.mechanic_states import IMechanicStatesEvents

@ReprInjector.simple('damageStacks', 'penetrationStacks', 'totalDamageBonus', 'totalPenetrationBonus')
class ReplaceableStacksState(typing.NamedTuple('ReplaceableStacksState', (
 (
  'damageStacks', int),
 (
  'penetrationStacks', int),
 (
  'damageBonus', float),
 (
  'penetrationBonus', float),
 (
  'maxStacks', int))), IMechanicState):

    @classmethod
    def fromComponentStatus(cls, status, params):
        return cls(status.damageStacks, status.penetrationStacks, params.damageBonus if params else 0.0, params.penetrationBonus if params else 0.0, params.maxStacks if params else 0)

    @property
    def totalDamageBonus(self):
        return self.damageStacks * self.damageBonus

    @property
    def totalPenetrationBonus(self):
        return self.penetrationStacks * self.penetrationBonus

    def isTransition(self, other):
        return self.damageStacks != other.damageStacks or self.penetrationStacks != other.penetrationStacks


@ReprInjector.withParent()
class ReplaceableStacksController(VehicleDynamicComponent, IMechanicComponent, IMechanicStatesComponent):

    def __init__(self):
        super(ReplaceableStacksController, self).__init__()
        self.__params = None
        self.__statesEvents = createReplaceableStacksStatesEvents(self)
        self.__mechanicPrefabSpawner = createMechanicPrefabSpawner(self.entity, self)
        self._initComponent()
        return

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.REPLACEABLE_STACKS

    @property
    def statesEvents(self):
        return self.__statesEvents

    def getComponentParams(self):
        return self.__params

    def getMechanicState(self):
        return ReplaceableStacksState.fromComponentStatus(self.abilityState, self.__params)

    def set_abilityState(self, *_):
        self._updateComponentAppearance()

    @eventHandler
    def onCollectAmmoStates(self, ammoStates):
        ammoStates[self.vehicleMechanicKey.uniqueName] = ReplaceableStacksAmmoState()

    def onDestroy(self):
        self.__statesEvents.destroy()
        super(ReplaceableStacksController, self).onDestroy()

    def _onAppearanceReady(self):
        super(ReplaceableStacksController, self)._onAppearanceReady()
        self.__statesEvents.processStatePrepared()

    def _onComponentAppearanceUpdate(self, **kwargs):
        super(ReplaceableStacksController, self)._onComponentAppearanceUpdate(**kwargs)
        self.__statesEvents.updateMechanicState(self.getMechanicState())

    def _onComponentAvatarUpdate(self, player):
        super(ReplaceableStacksController, self)._onComponentAvatarUpdate(player)
        player.updateVehicleAmmoStates()

    def _collectComponentParams(self, typeDescriptor):
        super(ReplaceableStacksController, self)._collectComponentParams(typeDescriptor)
        self.__params = getVehicleDescrMechanicParams(typeDescriptor, self.vehicleMechanicKey)