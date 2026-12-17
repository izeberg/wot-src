from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from resource_well.gui.impl.gen.view_models.views.lobby.tooltips.serial_number_tooltip_model import SerialNumberTooltipModel

class SerialNumberTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.resource_well.mono.lobby.tooltips.serial_number_tooltip())
        settings.model = SerialNumberTooltipModel()
        settings.args = args
        settings.kwargs = kwargs
        super(SerialNumberTooltip, self).__init__(settings)

    @property
    def viewModel(self):
        return super(SerialNumberTooltip, self).getViewModel()

    def _onLoading(self, productType, *args, **kwargs):
        super(SerialNumberTooltip, self)._onLoading(*args, **kwargs)
        self.viewModel.setProductType(productType)