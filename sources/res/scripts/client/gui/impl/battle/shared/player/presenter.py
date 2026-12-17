from __future__ import absolute_import
import typing
from gui.battle_control import avatar_getter
from gui.impl.gen.view_models.views.battle.shared.player_model import PlayerModel
from gui.impl.pub.view_component import ViewComponent
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.vehicle_passenger.passenger_ctrl import VehiclePassengerController
    from gui.battle_control.controllers.vehicle_state_ctrl import VehicleStateController

class PlayerPresenter(ViewComponent):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(PlayerPresenter, self).__init__(model=PlayerModel)

    @property
    def viewModel(self):
        return super(PlayerPresenter, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(PlayerPresenter, self)._onLoading(*args, **kwargs)
        self.__update()

    def _getEvents(self):
        events = ()
        arena = self.__sessionProvider.arenaVisitor.getArenaSubscription()
        if arena is not None:
            events += (
             (
              arena.onNewVehicleListReceived, self.__update),
             (
              arena.onVehicleAdded, self.__onVehicleChanged),
             (
              arena.onVehicleUpdated, self.__onVehicleChanged),
             (
              arena.onVehicleKilled, self.__onVehicleChanged),
             (
              arena.onVehicleRecovered, self.__onVehicleChanged))
        vehicleState = self.__getVehicleState()
        if vehicleState is not None:
            events += (
             (
              vehicleState.onPostMortemSwitched, self.__update),
             (
              vehicleState.onRespawnBaseMoving, self.__update))
        passengerCtrl = self.__getPassengerCtrl()
        if passengerCtrl is not None:
            events += (
             (
              passengerCtrl.onVehiclePassengerUpdate, self.__update),)
        return events

    def __getVehicleState(self):
        return self.__sessionProvider.shared.vehicleState

    def __getPassengerCtrl(self):
        return self.__sessionProvider.shared.vehiclePassenger

    def __onVehicleChanged(self, vehicleID, *_):
        if vehicleID == avatar_getter.getPlayerVehicleID():
            self.__update()

    def __update(self, *_):
        with self.viewModel as (model):
            model.setIsObserver(self.__sessionProvider.getCtx().isPlayerObserver())
            model.setIsObserverSeesAll(avatar_getter.isObserverSeesAll())