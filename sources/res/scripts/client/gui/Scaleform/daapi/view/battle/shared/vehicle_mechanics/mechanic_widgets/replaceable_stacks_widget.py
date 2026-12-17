from __future__ import absolute_import
import typing
from events_containers.common.containers import ContainersListener
from events_containers.components.life_cycle import IComponentLifeCycleListenerLogic
from events_handler import eventHandler
from gui.Scaleform.daapi.view.meta.ReplaceableStacksWidgetMeta import ReplaceableStacksWidgetMeta
from gui.veh_mechanics.battle.updaters.current_shell_updater import CurrentShellUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_life_cycle_updater import VehicleMechanicLifeCycleUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater import VehicleMechanicPassengerUpdater
from gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater import VehicleMechanicStatesUpdater
from items.vehicle_mechanics_types import VehicleMechanicKeys
from math_common import round_py2_style_int
from vehicles.mechanics.mechanic_states import IMechanicStatesListenerLogic
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.consumables.ammo_ctrl import _GunSettings
    from gui.veh_mechanics.battle.updaters.updaters_common import IViewUpdater
    from items.components.shared_components import ReplaceableStacksParams
    from ReplaceableStacksController import ReplaceableStacksState

class ReplaceableStacksMechanicWidget(ReplaceableStacksWidgetMeta, ContainersListener, IComponentLifeCycleListenerLogic, IMechanicStatesListenerLogic):

    def __init__(self):
        super(ReplaceableStacksMechanicWidget, self).__init__()
        self.__state = None
        self.__currentShellCD = None
        self.__gunSettings = None
        self.__lastSentValues = None
        return

    def _destroy(self):
        self.__state = None
        self.__currentShellCD = None
        self.__gunSettings = None
        self.__lastSentValues = None
        super(ReplaceableStacksMechanicWidget, self)._destroy()
        return

    @eventHandler
    def onComponentParamsCollected(self, params):
        self.as_setCapacityS(params.maxStacks)

    @eventHandler
    def onStatePrepared(self, state):
        self.__state = state
        self.as_updateStacksS(state.damageStacks, state.penetrationStacks, animate=False)
        self.__updateValues(isDamageBlink=False, isPenetrationBlink=False)

    @eventHandler
    def onStateTransition(self, prevState, newState):
        self.__state = newState
        self.as_updateStacksS(newState.damageStacks, newState.penetrationStacks, animate=True)
        self.__updateValues(isDamageBlink=newState.damageStacks > prevState.damageStacks, isPenetrationBlink=newState.penetrationStacks > prevState.penetrationStacks)

    @eventHandler
    def onStacksCapHit(self, state):
        self.as_stacksCapHitS()

    def onCurrentShellChanged(self, shellIntCD, shellQuantity, gunSettings):
        self.__currentShellCD = shellIntCD
        self.__gunSettings = gunSettings
        self.as_setNoShellsStateS(shellIntCD is None or shellQuantity <= 0)
        self.__updateValues(isDamageBlink=False, isPenetrationBlink=False)
        return

    def _getViewUpdaters(self):
        return [
         VehicleMechanicLifeCycleUpdater(VehicleMechanicKeys.REPLACEABLE_STACKS, self),
         VehicleMechanicPassengerUpdater(VehicleMechanicKeys.REPLACEABLE_STACKS, self),
         VehicleMechanicStatesUpdater(VehicleMechanicKeys.REPLACEABLE_STACKS, self),
         CurrentShellUpdater(self)]

    def __updateValues(self, isDamageBlink, isPenetrationBlink):
        state = self.__state
        gunSettings = self.__gunSettings
        if state is None or gunSettings is None or self.__currentShellCD is None:
            return
        damageValue = round_py2_style_int(gunSettings.getShellDescriptor(self.__currentShellCD).armorDamage[0] + state.totalDamageBonus)
        penetrationValue = round_py2_style_int(gunSettings.getPiercingPower(self.__currentShellCD) + state.totalPenetrationBonus)
        isDamageMax = state.damageStacks >= state.maxStacks
        isPenetrationMax = state.penetrationStacks >= state.maxStacks
        newValues = (
         damageValue, penetrationValue, isDamageMax, isPenetrationMax)
        if newValues == self.__lastSentValues and not isDamageBlink and not isPenetrationBlink:
            return
        else:
            self.__lastSentValues = newValues
            self.as_setValuesS(damageValue, penetrationValue, isDamageMax, isPenetrationMax, isDamageBlink, isPenetrationBlink)
            return