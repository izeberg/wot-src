from __future__ import absolute_import
import typing
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.prestige_points_info_tooltip_model import PrestigePointsInfoTooltipModel
if typing.TYPE_CHECKING:
    from comp7_core.gui.battle_results.reusable.shared import Comp7CoreVehicleSummarizeInfo

class PrestigePointsTooltip(ViewImpl):
    __slots__ = ('__prestigePointsInfo', )

    def __init__(self, prestigePointsInfo, layoutID=R.views.comp7.mono.lobby.tooltips.prestige_points_info_tooltip()):
        settings = ViewSettings(layoutID)
        settings.model = PrestigePointsInfoTooltipModel()
        super(PrestigePointsTooltip, self).__init__(settings)
        self.__prestigePointsInfo = prestigePointsInfo

    @property
    def viewModel(self):
        return super(PrestigePointsTooltip, self).getViewModel()

    def _onLoading(self):
        super(PrestigePointsTooltip, self)._onLoading()
        info = self.__prestigePointsInfo
        with self.viewModel.transaction() as (vm):
            prestigePoints = vm.getPrestigePoints()
            prestigePoints.set(PrestigePointsInfoTooltipModel.CAUSING_DAMAGE, info.prestigePointsCausingDamage)
            prestigePoints.set(PrestigePointsInfoTooltipModel.RECON_ASSIST, info.prestigePointsReconAssist)
            prestigePoints.set(PrestigePointsInfoTooltipModel.BATTLE_ASSIST, info.prestigePointsBattleAssist)
            prestigePoints.set(PrestigePointsInfoTooltipModel.SUPPORT, info.prestigePointsSupport)
            prestigePoints.set(PrestigePointsInfoTooltipModel.TACTICAL_ACTIVITY, info.prestigePointsTacticalActivity)

    def _finalize(self):
        self.__prestigePointsInfo = None
        super(PrestigePointsTooltip, self)._finalize()
        return