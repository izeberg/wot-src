from enum import Enum
from frameworks.wulf import ViewModel

class ArenaPeriod(Enum):
    IDLE = 'idle'
    WAITING = 'waiting'
    PREBATTLE = 'prebattle'
    BATTLE = 'battle'
    AFTERBATTLE = 'afterbattle'


class BattleStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(BattleStateModel, self).__init__(properties=properties, commands=commands)

    def getArenaPeriod(self):
        return ArenaPeriod(self._getString(0))

    def setArenaPeriod(self, value):
        self._setString(0, value.value)

    def getIsReplay(self):
        return self._getBool(1)

    def setIsReplay(self, value):
        self._setBool(1, value)

    def getIsLoading(self):
        return self._getBool(2)

    def setIsLoading(self, value):
        self._setBool(2, value)

    def getIsPrebattleSetupActive(self):
        return self._getBool(3)

    def setIsPrebattleSetupActive(self, value):
        self._setBool(3, value)

    def getIsPrebattleHighlights(self):
        return self._getBool(4)

    def setIsPrebattleHighlights(self, value):
        self._setBool(4, value)

    def _initialize(self):
        super(BattleStateModel, self)._initialize()
        self._addStringProperty('arenaPeriod', ArenaPeriod.IDLE.value)
        self._addBoolProperty('isReplay', False)
        self._addBoolProperty('isLoading', False)
        self._addBoolProperty('isPrebattleSetupActive', False)
        self._addBoolProperty('isPrebattleHighlights', False)