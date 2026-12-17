from resource_well.gui.impl.gen.view_models.views.lobby.enums import ProductType
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.common.vehicle_info_model import VehicleInfoModel

class AwardViewModel(ViewModel):
    __slots__ = ('showInHangar', 'close')

    def __init__(self, properties=4, commands=2):
        super(AwardViewModel, self).__init__(properties=properties, commands=commands)

    @property
    def vehicleInfo(self):
        return self._getViewModel(0)

    @staticmethod
    def getVehicleInfoType():
        return VehicleInfoModel

    def getPersonalNumber(self):
        return self._getString(1)

    def setPersonalNumber(self, value):
        self._setString(1, value)

    def getRewardIndex(self):
        return self._getNumber(2)

    def setRewardIndex(self, value):
        self._setNumber(2, value)

    def getProductType(self):
        return ProductType(self._getString(3))

    def setProductType(self, value):
        self._setString(3, value.value)

    def _initialize(self):
        super(AwardViewModel, self)._initialize()
        self._addViewModelProperty('vehicleInfo', VehicleInfoModel())
        self._addStringProperty('personalNumber', '')
        self._addNumberProperty('rewardIndex', 0)
        self._addStringProperty('productType', ProductType.STYLE.value)
        self.showInHangar = self._addCommand('showInHangar')
        self.close = self._addCommand('close')