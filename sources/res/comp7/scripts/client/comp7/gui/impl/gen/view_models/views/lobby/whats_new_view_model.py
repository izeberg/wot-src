from frameworks.wulf import Array, ViewModel
from comp7.gui.impl.gen.view_models.views.lobby.schedule_info_model import ScheduleInfoModel
from gui.impl.gen.view_models.views.lobby.common.vehicle_model import VehicleModel

class WhatsNewViewModel(ViewModel):
    __slots__ = ('onClose', 'onVideoOpen')

    def __init__(self, properties=3, commands=2):
        super(WhatsNewViewModel, self).__init__(properties=properties, commands=commands)

    @property
    def scheduleInfo(self):
        return self._getViewModel(0)

    @staticmethod
    def getScheduleInfoType():
        return ScheduleInfoModel

    def getRentalVehicles(self):
        return self._getArray(1)

    def setRentalVehicles(self, value):
        self._setArray(1, value)

    @staticmethod
    def getRentalVehiclesType():
        return VehicleModel

    def getNewAvailableVehicles(self):
        return self._getArray(2)

    def setNewAvailableVehicles(self, value):
        self._setArray(2, value)

    @staticmethod
    def getNewAvailableVehiclesType():
        return VehicleModel

    def _initialize(self):
        super(WhatsNewViewModel, self)._initialize()
        self._addViewModelProperty('scheduleInfo', ScheduleInfoModel())
        self._addArrayProperty('rentalVehicles', Array())
        self._addArrayProperty('newAvailableVehicles', Array())
        self.onClose = self._addCommand('onClose')
        self.onVideoOpen = self._addCommand('onVideoOpen')