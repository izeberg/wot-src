from frameworks.wulf import ViewModel

class BattleInfoModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BattleInfoModel, self).__init__(properties=properties, commands=commands)

    def getMapName(self):
        return self._getString(0)

    def setMapName(self, value):
        self._setString(0, value)

    def getBattleStartTime(self):
        return self._getNumber(1)

    def setBattleStartTime(self, value):
        self._setNumber(1, value)

    def getDuration(self):
        return self._getString(2)

    def setDuration(self, value):
        self._setString(2, value)

    def _initialize(self):
        super(BattleInfoModel, self)._initialize()
        self._addStringProperty('mapName', '')
        self._addNumberProperty('battleStartTime', 0)
        self._addStringProperty('duration', '')