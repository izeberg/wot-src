from frameworks.wulf import ViewModel

class HoResourceListTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=0, commands=0):
        super(HoResourceListTooltipModel, self).__init__(properties=properties, commands=commands)

    def _initialize(self):
        super(HoResourceListTooltipModel, self)._initialize()