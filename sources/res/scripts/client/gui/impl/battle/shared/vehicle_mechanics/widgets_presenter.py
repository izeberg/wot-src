from __future__ import absolute_import
import typing
from future.utils import viewitems
from events_handler import eventHandler
from gui.battle_control.controllers.vehicle_passenger import hasVehiclePassengerCtrl, VehiclePassengerInfoWatcher
from gui.impl.gen import R
from gui.impl.pub.view_component import ViewComponent
from gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater import IVehicleTrackedMechanicsView, VehicleTrackedMechanicsUpdater
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdatersCollection
from items.vehicle_mechanics_types import VehicleMechanicKeys
if typing.TYPE_CHECKING:
    from frameworks.wulf import ViewModel
    from gui.battle_control.controllers.vehicle_passenger import IVehiclePassengerController
    from items.vehicle_mechanics_types import VehicleMechanicKey
_WIDGET_ALIASES_BY_MECHANIC = {VehicleMechanicKeys.MENACING_GAZE: (
                                     R.aliases.battle.shared.vehicle_mechanics.menacing_gaze.ability(),
                                     R.aliases.battle.shared.vehicle_mechanics.menacing_gaze.progress())}

class VehicleMechanicsWidgetsPresenter(ViewComponent, VehiclePassengerInfoWatcher, IVehicleTrackedMechanicsView):

    def __init__(self):
        super(VehicleMechanicsWidgetsPresenter, self).__init__()
        self.__updatersCollection = ViewUpdatersCollection()
        self.__trackedMechanics = set()

    @eventHandler
    def onTrackedMechanicsUpdate(self, mechanics):
        self.__trackedMechanics = set(mechanics)
        self.__updateVisibility()

    @property
    def viewModel(self):
        return super(VehicleMechanicsWidgetsPresenter, self).getViewModel()

    def _getChildComponents(self):
        return ()

    def _onLoaded(self, *args, **kwargs):
        super(VehicleMechanicsWidgetsPresenter, self)._onLoaded(*args, **kwargs)
        self.__updatersCollection.initialize([VehicleTrackedMechanicsUpdater(self)])
        self.startVehiclePassengerLateListening(self.__onVehicleControlling)

    def _finalize(self):
        self.stopVehiclePassengerListening(self.__onVehicleControlling)
        self.__updatersCollection.finalize()
        self.__trackedMechanics = set()
        super(VehicleMechanicsWidgetsPresenter, self)._finalize()

    def __onVehicleControlling(self, *_, **__):
        self.__updateVisibility()

    @hasVehiclePassengerCtrl(defReturn=False)
    def __getVisibleByPassenger(self, passengerCtrl=None):
        return passengerCtrl.isCurrentVehicleAlive and passengerCtrl.isCurrentVehicleFPV

    def __updateVisibility(self):
        isVisibleForPassenger = self.__getVisibleByPassenger()
        for mechanic, resIds in viewitems(_WIDGET_ALIASES_BY_MECHANIC):
            isMechanicVisible = isVisibleForPassenger and mechanic in self.__trackedMechanics
            for resId in resIds:
                self.__enableComponent(isMechanicVisible, resId)

    def __enableComponent(self, isVisible, resId):
        child = self.getChildByPosId(resId)
        if child is None:
            if isVisible:
                self._constructChild(resId)
        else:
            child.setEnabled(isVisible)
        return