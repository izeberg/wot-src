from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_rewards_renderer_model import HoRewardsRendererModel

class HoLevelsRewardsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoLevelsRewardsModel, self).__init__(properties=properties, commands=commands)

    @property
    def rewardRenderers(self):
        return self._getViewModel(0)

    @staticmethod
    def getRewardRenderersType():
        return HoRewardsRendererModel

    def _initialize(self):
        super(HoLevelsRewardsModel, self)._initialize()
        self._addViewModelProperty('rewardRenderers', UserListModel())