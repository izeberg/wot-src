from __future__ import absolute_import
import typing
from gui.impl.gen.view_models.views.battle.shared.vehicle_state_model import VehicleStateModel
from gui.impl.pub.view_component import ViewComponent
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.vehicle_passenger.passenger_ctrl import VehiclePassengerController
    from gui.battle_control.controllers.vehicle_state_ctrl import VehicleStateController

class VehicleStatePresenter(ViewComponent):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(VehicleStatePresenter, self).__init__(model=VehicleStateModel)

    @property
    def viewModel(self):
        return super(VehicleStatePresenter, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(VehicleStatePresenter, self)._onLoading(*args, **kwargs)
        self.__onVehiclePassengerUpdate()

    def _getEvents(self):
        events = ()
        vehicleState = self.__getVehicleState()
        if vehicleState is not None:
            events += (
             (
              vehicleState.onPostMortemSwitched, self.__onPostMortemSwitched),
             (
              vehicleState.onRespawnBaseMoving, self.__onRespawnBaseMoving))
        passengerCtrl = self.__getPassengerCtrl()
        if passengerCtrl is not None:
            events += (
             (
              passengerCtrl.onVehiclePassengerUpdate, self.__onVehiclePassengerUpdate),)
        return events

    def __getVehicleState(self):
        return self.__sessionProvider.shared.vehicleState

    def __getPassengerCtrl(self):
        return self.__sessionProvider.shared.vehiclePassenger

    def __onPostMortemSwitched(self, noRespawnPossible, respawnAvailable):
        self.viewModel.setIsRespawnAvailable(not noRespawnPossible)

    def __onRespawnBaseMoving(self):
        self.viewModel.setIsRespawnAvailable(False)

    def __onVehiclePassengerUpdate(self, *_):
        passengerCtrl = self.__getPassengerCtrl()
        if passengerCtrl is None:
            return
        else:
            with self.viewModel as (model):
                model.setObservedID(passengerCtrl.currentVehicleID)
                model.setCurrentID(passengerCtrl.playerVehicleID)
                model.setIsAlive(passengerCtrl.isCurrentVehicleAlive)
                model.setIsFPV(passengerCtrl.isCurrentVehicleFPV)
            return