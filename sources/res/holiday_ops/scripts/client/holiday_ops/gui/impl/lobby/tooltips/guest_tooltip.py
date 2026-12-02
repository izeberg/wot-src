from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.tooltips.ho_guest_tooltip_model import HoGuestTooltipModel, GuestType

class GuestTooltip(ViewImpl):
    __slots__ = ('__guestType', )

    def __init__(self, guestType=GuestType.HO_SACK_OWNER.value):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops.tooltips.ho_guest_tooltip())
        settings.model = HoGuestTooltipModel()
        self.__guestType = guestType
        super(GuestTooltip, self).__init__(settings)

    @property
    def viewModel(self):
        return super(GuestTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(GuestTooltip, self)._onLoading()
        with self.viewModel.transaction() as (model):
            guestType = self.__getGuestType()
            model.setGuestType(guestType)

    def __getGuestType(self):
        if self.__guestType == GuestType.HO_SACK_OWNER.value:
            return GuestType.HO_SACK_OWNER
        else:
            return