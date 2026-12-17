from frameworks.wulf import ViewModel

class PlayerModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PlayerModel, self).__init__(properties=properties, commands=commands)

    def getIsObserver(self):
        return self._getBool(0)

    def setIsObserver(self, value):
        self._setBool(0, value)

    def getIsObserverSeesAll(self):
        return self._getBool(1)

    def setIsObserverSeesAll(self, value):
        self._setBool(1, value)

    def _initialize(self):
        super(PlayerModel, self)._initialize()
        self._addBoolProperty('isObserver', False)
        self._addBoolProperty('isObserverSeesAll', False)