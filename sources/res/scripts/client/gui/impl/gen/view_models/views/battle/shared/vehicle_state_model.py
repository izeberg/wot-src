from frameworks.wulf import ViewModel

class VehicleStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(VehicleStateModel, self).__init__(properties=properties, commands=commands)

    def getObservedID(self):
        return self._getNumber(0)

    def setObservedID(self, value):
        self._setNumber(0, value)

    def getCurrentID(self):
        return self._getNumber(1)

    def setCurrentID(self, value):
        self._setNumber(1, value)

    def getIsRespawnAvailable(self):
        return self._getBool(2)

    def setIsRespawnAvailable(self, value):
        self._setBool(2, value)

    def getIsAlive(self):
        return self._getBool(3)

    def setIsAlive(self, value):
        self._setBool(3, value)

    def getIsFPV(self):
        return self._getBool(4)

    def setIsFPV(self, value):
        self._setBool(4, value)

    def _initialize(self):
        super(VehicleStateModel, self)._initialize()
        self._addNumberProperty('observedID', 0)
        self._addNumberProperty('currentID', 0)
        self._addBoolProperty('isRespawnAvailable', False)
        self._addBoolProperty('isAlive', True)
        self._addBoolProperty('isFPV', True)