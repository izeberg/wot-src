from frameworks.wulf import ViewModel

class HoRandomResourceTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoRandomResourceTooltipModel, self).__init__(properties=properties, commands=commands)

    def getResourceValue(self):
        return self._getNumber(0)

    def setResourceValue(self, value):
        self._setNumber(0, value)

    def getIsShownFromStore(self):
        return self._getBool(1)

    def setIsShownFromStore(self, value):
        self._setBool(1, value)

    def _initialize(self):
        super(HoRandomResourceTooltipModel, self)._initialize()
        self._addNumberProperty('resourceValue', 0)
        self._addBoolProperty('isShownFromStore', False)