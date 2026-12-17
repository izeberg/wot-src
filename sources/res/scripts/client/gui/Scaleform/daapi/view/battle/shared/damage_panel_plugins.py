from __future__ import absolute_import
import typing
from events_containers.common.containers import ContainersListener
from events_containers.components.life_cycle import IComponentLifeCycleListenerLogic
from events_handler import eventHandler
from gui.Scaleform.daapi.view.battle.shared.formatters import normalizeHealthPercent
from gui.shared.utils.plugins import IPlugin, PluginsCollection
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_life_cycle_updater import VehicleMechanicLifeCycleUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater import IVehicleTrackedMechanicsView, VehicleTrackedMechanicsUpdater
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdatersCollection
from items.vehicle_mechanics_types import VehicleMechanicKeys
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from gui.veh_mechanics.battle.updaters.updaters_common import IViewUpdater
    from gui.Scaleform.daapi.view.battle.shared.damage_panel import DamagePanel
    from items.components.shared_components import SelfHPRecoveryParams
    from items.vehicle_mechanics_types import VehicleMechanicKey
    from vehicles.mechanics.generic_mechanics.self_hp_recovery import SelfHPRecoveryMechanicState

class DamagePanelPlugin(IPlugin):
    __slots__ = ('__updatersCollection', )

    def __init__(self, parentObj):
        super(DamagePanelPlugin, self).__init__(parentObj)
        self.__updatersCollection = ViewUpdatersCollection()

    def start(self):
        super(DamagePanelPlugin, self).start()
        self.__updatersCollection.initialize(self._getViewUpdaters())

    def stop(self):
        self._clearParentState()
        self.__updatersCollection.finalize()
        super(DamagePanelPlugin, self).stop()

    def fini(self):
        self.__updatersCollection.destroy()
        super(DamagePanelPlugin, self).fini()

    def _clearParentState(self):
        pass

    def _getViewUpdaters(self):
        return []


class SelfHpRecoveryMechanicPlugin(DamagePanelPlugin, ContainersListener, IComponentLifeCycleListenerLogic, IMechanicStatesListenerLogic):
    __slots__ = ('__isActive', '__healValue')

    def __init__(self, parentObj):
        super(SelfHpRecoveryMechanicPlugin, self).__init__(parentObj)
        self.__isActive = False
        self.__healValue = 0

    @eventHandler
    def onComponentParamsCollected(self, params):
        self.__healValue = params.healValue
        self.__updateView()

    @eventHandler
    def onStatePrepared(self, state):
        self.__invalidateState(state)

    @eventHandler
    def onStateTransition(self, prevState, newState):
        self.__invalidateState(newState)

    def _getViewUpdaters(self):
        return [
         VehicleMechanicLifeCycleUpdater(VehicleMechanicKeys.SELF_HP_RECOVERY, self),
         VehicleMechanicStatesUpdater(VehicleMechanicKeys.SELF_HP_RECOVERY, self)]

    def _clearParentState(self):
        self.parentObj.as_setIsMovementBlockedS(False)
        self.parentObj.as_setHealthRestoreDeltaS(0)

    def __invalidateState(self, state):
        self.__isActive = state.isActive
        self.__updateView()

    def __updateView(self):
        self.parentObj.as_setIsMovementBlockedS(self.__isActive)
        self.parentObj.as_setHealthRestoreDeltaS(self.__getHealthDelta())

    def __getHealthDelta(self):
        maxHealth = self.parentObj.maxHealth
        if not self.__isActive or not self.__healValue or maxHealth <= 0:
            return 0
        return normalizeHealthPercent(min(self.__healValue, maxHealth), maxHealth)


class VehicleMechanicsPlugin(PluginsCollection, IVehicleTrackedMechanicsView):
    _VEHICLE_MECHANIC_PLUGINS_MAP = {VehicleMechanicKeys.SELF_HP_RECOVERY: SelfHpRecoveryMechanicPlugin}

    def __init__(self, parentObj):
        super(VehicleMechanicsPlugin, self).__init__(parentObj)
        self.__updatersCollection = ViewUpdatersCollection()
        self.__trackedMechanics = set()

    def start(self):
        super(VehicleMechanicsPlugin, self).start()
        self.__updatersCollection.initialize([VehicleTrackedMechanicsUpdater(self)])

    def stop(self):
        self.__updatersCollection.finalize()
        self.__removeTrackedMechanics(self.__trackedMechanics)
        self.__trackedMechanics.clear()
        super(VehicleMechanicsPlugin, self).stop()

    def fini(self):
        self.__updatersCollection.destroy()
        super(VehicleMechanicsPlugin, self).fini()

    @eventHandler
    def onTrackedMechanicsUpdate(self, mechanics):
        newMechanics = set(mechanics)
        self.__removeTrackedMechanics(self.__trackedMechanics - newMechanics)
        self.__addTrackedMechanics(newMechanics - self.__trackedMechanics)
        self.__trackedMechanics = newMechanics

    def __addTrackedMechanics(self, mechanics):
        self.addPlugins({mechanic.uniqueName:self._VEHICLE_MECHANIC_PLUGINS_MAP[mechanic] for mechanic in mechanics if mechanic in self._VEHICLE_MECHANIC_PLUGINS_MAP}, autoStart=True)

    def __removeTrackedMechanics(self, mechanics):
        self.removePlugins(*[ mechanic.uniqueName for mechanic in mechanics ])


def createPlugins():
    return {'vehicleMechanics': VehicleMechanicsPlugin}