from frameworks.wulf import Array, ViewModel
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.prime_time_server_model import PrimeTimeServerModel

class PrimeTimeScheduleTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(PrimeTimeScheduleTooltipModel, self).__init__(properties=properties, commands=commands)

    def getServers(self):
        return self._getArray(0)

    def setServers(self, value):
        self._setArray(0, value)

    @staticmethod
    def getServersType():
        return PrimeTimeServerModel

    def getIsAllServersUnavailable(self):
        return self._getBool(1)

    def setIsAllServersUnavailable(self, value):
        self._setBool(1, value)

    def _initialize(self):
        super(PrimeTimeScheduleTooltipModel, self)._initialize()
        self._addArrayProperty('servers', Array())
        self._addBoolProperty('isAllServersUnavailable', False)