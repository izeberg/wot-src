from frameworks.wulf import Array, ViewModel
from hot_n_cold.gui.impl.gen.view_models.views.lobby.tooltips.hot_n_cold_modifier_row_model import HotNColdModifierRowModel

class HotNColdModifiersTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HotNColdModifiersTooltipModel, self).__init__(properties=properties, commands=commands)

    def getModifiersDomain(self):
        return self._getString(0)

    def setModifiersDomain(self, value):
        self._setString(0, value)

    def getRows(self):
        return self._getArray(1)

    def setRows(self, value):
        self._setArray(1, value)

    @staticmethod
    def getRowsType():
        return HotNColdModifierRowModel

    def _initialize(self):
        super(HotNColdModifiersTooltipModel, self)._initialize()
        self._addStringProperty('modifiersDomain', '')
        self._addArrayProperty('rows', Array())