from resource_well.gui.impl.gen.view_models.views.lobby.enums import ProductType
from frameworks.wulf import ViewModel

class RewardInfoModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(RewardInfoModel, self).__init__(properties=properties, commands=commands)

    def getVehicleName(self):
        return self._getString(0)

    def setVehicleName(self, value):
        self._setString(0, value)

    def getProductType(self):
        return ProductType(self._getString(1))

    def setProductType(self, value):
        self._setString(1, value.value)

    def _initialize(self):
        super(RewardInfoModel, self)._initialize()
        self._addStringProperty('vehicleName', '')
        self._addStringProperty('productType', ProductType.STYLE.value)