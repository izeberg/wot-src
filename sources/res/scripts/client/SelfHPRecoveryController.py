from __future__ import absolute_import
import typing, logging
from events_handler import eventHandler
from gui.battle_control.battle_constants import FEEDBACK_EVENT_ID
from gui.shared.utils.decorators import ReprInjector
from helpers.dependency import descriptor
from items.vehicle_mechanics_types import VehicleMechanicKey, VehicleMechanicKeys
from skeletons.gui.battle_session import IBattleSessionProvider
from vehicle_appearance.constants import AppearanceState
from vehicles.components.vehicle_component import VehicleDynamicComponent
from vehicles.components.vehicle_prefabs import createMechanicPrefabSpawner
from vehicles.mechanics.common import IMechanicComponent
from vehicles.mechanics.mechanic_constants import VehicleMechanicCommand
from vehicles.mechanics.mechanic_commands import IMechanicCommandsComponent, createMechanicCommandsEvents
from vehicles.mechanics.mechanic_helpers import getVehicleDescrMechanicParams
from vehicles.mechanics.mechanic_inputs import createSelfHPRecoveryInput
from vehicles.mechanics.mechanic_states import IMechanicStatesComponent
from vehicles.mechanics.generic_mechanics.self_hp_recovery import DEFAULT_SELF_HP_RECOVERY_MECHANIC_STATE, SelfHPRecoveryMechanicState, SelfHPRecoveryAmmoState, createSelfHPRecoveryStatesEvents
if typing.TYPE_CHECKING:
    from vehicles.mechanics.mechanic_states import IMechanicStatesEvents
    from vehicles.mechanics.mechanic_commands import IMechanicCommandsEvents
    from items.components.shared_components import SelfHPRecoveryParams
_logger = logging.getLogger(__name__)
ALT_ACTIVATION_HOLD_DURATION = 2

@ReprInjector.withParent()
class SelfHPRecoveryController(VehicleDynamicComponent, IMechanicComponent, IMechanicCommandsComponent, IMechanicStatesComponent):
    __session = descriptor(IBattleSessionProvider)
    _ACTIVATE_MODE_INPUT_PROFILE_NAME = 'HOLD_ABILITY_INPUT_PROFILE'
    _ACTIVATE_MODE_INPUT_ACTION_NAME = 'HOLD_ABILITY_INPUT_ACTION'
    APPEARANCE_READY_STATE = AppearanceState.COMPONENTS_CREATED

    def __init__(self):
        super(SelfHPRecoveryController, self).__init__()
        self.__mechanicInput = None
        self.__mechanicParams = None
        self.__mechanicState = DEFAULT_SELF_HP_RECOVERY_MECHANIC_STATE
        self.__mechanicPrefabSpawner = createMechanicPrefabSpawner(self.entity, self)
        self.__statesEvents = createSelfHPRecoveryStatesEvents(self.entity, self)
        self.__commandsEvents = createMechanicCommandsEvents(self)
        self.__isAvailableOnPreparing = False
        self._initComponent()
        return

    @property
    def vehicleMechanicKey(self):
        return VehicleMechanicKeys.SELF_HP_RECOVERY

    @property
    def statesEvents(self):
        return self.__statesEvents

    @property
    def commandsEvents(self):
        return self.__commandsEvents

    def getComponentParams(self):
        return self.__mechanicParams

    def getMechanicState(self):
        return self.__mechanicState

    def set_status(self, _=None):
        self._updateComponentAppearance()
        self._updateComponentAvatar()

    @eventHandler
    def onCollectAmmoStates(self, ammoStates):
        if self.__mechanicParams is not None:
            ammoStates[self.vehicleMechanicKey.uniqueName] = SelfHPRecoveryAmmoState(self.__mechanicState, self.__mechanicParams.canShoot)
        return

    def onDestroy(self):
        self.__commandsEvents.destroy()
        self.__statesEvents.destroy()
        self.__mechanicInput = None
        super(SelfHPRecoveryController, self).onDestroy()
        return

    def _onAppearanceReady(self):
        super(SelfHPRecoveryController, self)._onAppearanceReady()
        self.__updateMechanicState()
        self.__statesEvents.processStatePrepared()

    def _onAvatarReady(self, player):
        super(SelfHPRecoveryController, self)._onAvatarReady(player)
        if self.__mechanicInput is None:
            self.__mechanicInput = createSelfHPRecoveryInput(self, activateProfileName=self._ACTIVATE_MODE_INPUT_PROFILE_NAME, activateActionName=self._ACTIVATE_MODE_INPUT_ACTION_NAME, activateCallback=self.__tryToggle, startingCallback=self.__onPreparing, cancelCallback=self.__onCanceled)
        return

    def _onComponentAppearanceUpdate(self, **kwargs):
        super(SelfHPRecoveryController, self)._onComponentAppearanceUpdate(**kwargs)
        self.__updateMechanicState()
        self.__statesEvents.updateMechanicState(self.getMechanicState())

    def _onComponentAvatarUpdate(self, player):
        super(SelfHPRecoveryController, self)._onComponentAvatarUpdate(player)
        player.updateVehicleAmmoStates()

    def _collectComponentParams(self, typeDescriptor):
        super(SelfHPRecoveryController, self)._collectComponentParams(typeDescriptor)
        self.__mechanicParams = getVehicleDescrMechanicParams(typeDescriptor, self.vehicleMechanicKey)

    def __onPreparing(self):
        self.__isAvailableOnPreparing = self.__mechanicState.isAvailable or self.__mechanicState.isActive
        self.__commandsEvents.processMechanicCommand(VehicleMechanicCommand.PREPARING)

    def __onCanceled(self):
        self.__commandsEvents.processMechanicCommand(VehicleMechanicCommand.CANCELLED)

    def __tryToggle(self):
        if not self.__isAvailableOnPreparing:
            return
        if self.__mechanicState.isAvailable:
            self.__commandsEvents.processMechanicCommand(VehicleMechanicCommand.ACTIVATE)
            self.cell.tryActivate()
        elif self.__mechanicState.isActive:
            self.__commandsEvents.processMechanicCommand(VehicleMechanicCommand.DEACTIVATE)
            self.cell.tryDeactivate()

    def __updateMechanicState(self):
        self.__mechanicState = SelfHPRecoveryMechanicState.fromComponentStatus(self.status) if self.status is not None else DEFAULT_SELF_HP_RECOVERY_MECHANIC_STATE
        self.__session.shared.feedback.onVehicleFeedbackReceived(FEEDBACK_EVENT_ID.SELF_HP_RECOVERY_STATE_CHANGE, self.entity.id, self.__mechanicState)
        return