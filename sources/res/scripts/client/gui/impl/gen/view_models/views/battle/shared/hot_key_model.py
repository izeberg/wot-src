from frameworks.wulf import ViewModel

class HotKeyModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(HotKeyModel, self).__init__(properties=properties, commands=commands)

    def getCommand(self):
        return self._getString(0)

    def setCommand(self, value):
        self._setString(0, value)

    def getKeyName(self):
        return self._getString(1)

    def setKeyName(self, value):
        self._setString(1, value)

    def getPressTime(self):
        return self._getNumber(2)

    def setPressTime(self, value):
        self._setNumber(2, value)

    def getIsLong(self):
        return self._getBool(3)

    def setIsLong(self, value):
        self._setBool(3, value)

    def _initialize(self):
        super(HotKeyModel, self)._initialize()
        self._addStringProperty('command', '')
        self._addStringProperty('keyName', '')
        self._addNumberProperty('pressTime', 0)
        self._addBoolProperty('isLong', False)