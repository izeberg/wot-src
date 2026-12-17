from frameworks.wulf import Array, ViewModel
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.prime_time_server_period_model import PrimeTimeServerPeriodModel

class PrimeTimeServerModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PrimeTimeServerModel, self).__init__(properties=properties, commands=commands)

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)

    def getPeriods(self):
        return self._getArray(1)

    def setPeriods(self, value):
        self._setArray(1, value)

    @staticmethod
    def getPeriodsType():
        return PrimeTimeServerPeriodModel

    def _initialize(self):
        super(PrimeTimeServerModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addArrayProperty('periods', Array())