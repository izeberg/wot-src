from frameworks.wulf import ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_resource_model import HoResourceModel

class HoResourceShopTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoResourceShopTooltipModel, self).__init__(properties=properties, commands=commands)

    @property
    def resource(self):
        return self._getViewModel(0)

    @staticmethod
    def getResourceType():
        return HoResourceModel

    def _initialize(self):
        super(HoResourceShopTooltipModel, self)._initialize()
        self._addViewModelProperty('resource', HoResourceModel())