from frameworks.wulf import ViewModel

class HotNColdStateModel(ViewModel):
    __slots__ = ('onHeatLockRibbonFadedOut', )

    def __init__(self, properties=9, commands=1):
        super(HotNColdStateModel, self).__init__(properties=properties, commands=commands)

    def getLevel(self):
        return self._getNumber(0)

    def setLevel(self, value):
        self._setNumber(0, value)

    def getStartTime(self):
        return self._getNumber(1)

    def setStartTime(self, value):
        self._setNumber(1, value)

    def getDuration(self):
        return self._getNumber(2)

    def setDuration(self, value):
        self._setNumber(2, value)

    def getLifestealPercentage(self):
        return self._getNumber(3)

    def setLifestealPercentage(self, value):
        self._setNumber(3, value)

    def getIsLifestealBoosted(self):
        return self._getBool(4)

    def setIsLifestealBoosted(self, value):
        self._setBool(4, value)

    def getIsColorBlind(self):
        return self._getBool(5)

    def setIsColorBlind(self, value):
        self._setBool(5, value)

    def getIsHeatLockRibbonShown(self):
        return self._getBool(6)

    def setIsHeatLockRibbonShown(self, value):
        self._setBool(6, value)

    def getIsHeatLockRibbonAlly(self):
        return self._getBool(7)

    def setIsHeatLockRibbonAlly(self, value):
        self._setBool(7, value)

    def getIsStateChange(self):
        return self._getBool(8)

    def setIsStateChange(self, value):
        self._setBool(8, value)

    def _initialize(self):
        super(HotNColdStateModel, self)._initialize()
        self._addNumberProperty('level', 0)
        self._addNumberProperty('startTime', 0)
        self._addNumberProperty('duration', 0)
        self._addNumberProperty('lifestealPercentage', 0)
        self._addBoolProperty('isLifestealBoosted', False)
        self._addBoolProperty('isColorBlind', False)
        self._addBoolProperty('isHeatLockRibbonShown', False)
        self._addBoolProperty('isHeatLockRibbonAlly', False)
        self._addBoolProperty('isStateChange', False)
        self.onHeatLockRibbonFadedOut = self._addCommand('onHeatLockRibbonFadedOut')