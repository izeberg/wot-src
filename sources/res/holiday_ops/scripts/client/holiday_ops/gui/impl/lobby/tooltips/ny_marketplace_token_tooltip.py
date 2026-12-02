from __future__ import absolute_import
from frameworks.wulf import ViewSettings, ViewModel
from gui.impl.gen import R
from gui.impl.pub import ViewImpl

class NyMarketplaceTokenTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_marketplace_token_tooltip())
        settings.model = ViewModel()
        super(NyMarketplaceTokenTooltip, self).__init__(settings)