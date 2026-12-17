from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.page.header.fight_start_tooltip_model import FightStartTooltipModel

class FightStartModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(FightStartModel, self).__init__(properties=properties, commands=commands)

    @property
    def tooltip(self):
        return self._getViewModel(0)

    @staticmethod
    def getTooltipType():
        return FightStartTooltipModel

    def _initialize(self):
        super(FightStartModel, self)._initialize()
        self._addViewModelProperty('tooltip', FightStartTooltipModel())