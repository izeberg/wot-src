from __future__ import absolute_import
from frameworks.wulf import ViewSettings, ViewModel
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_resource_list_tooltip_model import HoResourceListTooltipModel

class NyResourceListTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_resource_list_tooltip(), model=ViewModel())
        super(NyResourceListTooltip, self).__init__(settings)

    @property
    def viewModel(self):
        return super(NyResourceListTooltip, self).getViewModel()