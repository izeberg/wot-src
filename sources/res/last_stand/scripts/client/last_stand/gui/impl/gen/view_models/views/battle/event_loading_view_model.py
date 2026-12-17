from frameworks.wulf import ViewModel

class EventLoadingViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(EventLoadingViewModel, self).__init__(properties=properties, commands=commands)

    def getCurrentProgress(self):
        return self._getNumber(0)

    def setCurrentProgress(self, value):
        self._setNumber(0, value)

    def getArenaGeometryName(self):
        return self._getString(1)

    def setArenaGeometryName(self, value):
        self._setString(1, value)

    def getDifficultyLevel(self):
        return self._getNumber(2)

    def setDifficultyLevel(self, value):
        self._setNumber(2, value)

    def _initialize(self):
        super(EventLoadingViewModel, self)._initialize()
        self._addNumberProperty('currentProgress', 0)
        self._addStringProperty('arenaGeometryName', '')
        self._addNumberProperty('difficultyLevel', 0)