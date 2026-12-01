from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_resource_box_tooltip_model import HoResourceBoxTooltipModel

class NyResourceBoxTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_resource_box_tooltip())
        settings.model = HoResourceBoxTooltipModel()
        settings.args = args
        settings.kwargs = kwargs
        super(NyResourceBoxTooltip, self).__init__(settings)

    @property
    def viewModel(self):
        return super(NyResourceBoxTooltip, self).getViewModel()

    def _onLoading(self, isFriendsList, *args, **kwargs):
        super(NyResourceBoxTooltip, self)._onLoading()
        with self.viewModel.transaction() as (model):
            model.setIsFriendsList(isFriendsList)