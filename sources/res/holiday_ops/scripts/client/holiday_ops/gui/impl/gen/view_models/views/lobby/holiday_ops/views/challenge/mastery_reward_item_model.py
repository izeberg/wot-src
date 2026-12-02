from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.reward_item_model import RewardItemModel

class MasteryRewardItemModel(RewardItemModel):
    __slots__ = ()

    def __init__(self, properties=17, commands=0):
        super(MasteryRewardItemModel, self).__init__(properties=properties, commands=commands)

    def getIntCD(self):
        return self._getNumber(16)

    def setIntCD(self, value):
        self._setNumber(16, value)

    def _initialize(self):
        super(MasteryRewardItemModel, self)._initialize()
        self._addNumberProperty('intCD', 0)