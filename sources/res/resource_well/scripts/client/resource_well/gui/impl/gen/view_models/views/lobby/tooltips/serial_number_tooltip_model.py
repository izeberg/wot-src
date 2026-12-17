from resource_well.gui.impl.gen.view_models.views.lobby.enums import ProductType
from frameworks.wulf import ViewModel

class SerialNumberTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(SerialNumberTooltipModel, self).__init__(properties=properties, commands=commands)

    def getProductType(self):
        return ProductType(self._getString(0))

    def setProductType(self, value):
        self._setString(0, value.value)

    def _initialize(self):
        super(SerialNumberTooltipModel, self)._initialize()
        self._addStringProperty('productType', ProductType.STYLE.value)