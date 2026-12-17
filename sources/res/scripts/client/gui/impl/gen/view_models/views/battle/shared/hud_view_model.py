from frameworks.wulf import ViewModel

class HudViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=0, commands=0):
        super(HudViewModel, self).__init__(properties=properties, commands=commands)

    def _initialize(self):
        super(HudViewModel, self)._initialize()