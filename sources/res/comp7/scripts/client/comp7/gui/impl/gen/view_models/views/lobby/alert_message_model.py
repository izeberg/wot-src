from frameworks.wulf import Array
from comp7.gui.impl.gen.view_models.views.lobby.base_event_state_model import BaseEventStateModel

class AlertMessageModel(BaseEventStateModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=5, commands=1):
        super(AlertMessageModel, self).__init__(properties=properties, commands=commands)

    def getBanTimeleftInSeconds(self):
        return self._getNumber(1)

    def setBanTimeleftInSeconds(self, value):
        self._setNumber(1, value)

    def getStartEventDateTime(self):
        return self._getString(2)

    def setStartEventDateTime(self, value):
        self._setString(2, value)

    def getLevels(self):
        return self._getArray(3)

    def setLevels(self, value):
        self._setArray(3, value)

    @staticmethod
    def getLevelsType():
        return int

    def getMinVehiclesRequired(self):
        return self._getNumber(4)

    def setMinVehiclesRequired(self, value):
        self._setNumber(4, value)

    def _initialize(self):
        super(AlertMessageModel, self)._initialize()
        self._addNumberProperty('banTimeleftInSeconds', 0)
        self._addStringProperty('startEventDateTime', '')
        self._addArrayProperty('levels', Array())
        self._addNumberProperty('minVehiclesRequired', 0)
        self.onClick = self._addCommand('onClick')