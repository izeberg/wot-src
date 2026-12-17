from enum import Enum
from frameworks.wulf import ViewModel

class BuffName(Enum):
    DAMAGE = 'damage'


class MenacingGazeBuffModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(MenacingGazeBuffModel, self).__init__(properties=properties, commands=commands)

    def getName(self):
        return BuffName(self._getString(0))

    def setName(self, value):
        self._setString(0, value.value)

    def getValue(self):
        return self._getNumber(1)

    def setValue(self, value):
        self._setNumber(1, value)

    def _initialize(self):
        super(MenacingGazeBuffModel, self)._initialize()
        self._addStringProperty('name', BuffName.DAMAGE.value)
        self._addNumberProperty('value', 0)