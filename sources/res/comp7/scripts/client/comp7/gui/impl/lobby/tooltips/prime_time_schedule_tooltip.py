from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from frameworks.wulf.view.array import fillViewModelsArray
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from helpers import dependency, time_utils
from items.writers.c11n_writers import natsorted
from skeletons.gui.game_control import IComp7Controller
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.prime_time_schedule_tooltip_model import PrimeTimeScheduleTooltipModel
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.prime_time_server_model import PrimeTimeServerModel
from comp7.gui.impl.gen.view_models.views.lobby.tooltips.prime_time_server_period_model import PrimeTimeServerPeriodModel

class PrimeTimeScheduleTooltip(ViewImpl):
    __slots__ = ()
    __comp7Controller = dependency.descriptor(IComp7Controller)

    def __init__(self, layoutID=R.views.comp7.mono.lobby.tooltips.prime_time_schedule_tooltip()):
        settings = ViewSettings(layoutID)
        settings.model = PrimeTimeScheduleTooltipModel()
        super(PrimeTimeScheduleTooltip, self).__init__(settings)

    def _getEvents(self):
        return (
         (
          self.__comp7Controller.onModeConfigChanged, self.__updateData),
         (
          self.__comp7Controller.onStatusUpdated, self.__updateData))

    @property
    def viewModel(self):
        return super(PrimeTimeScheduleTooltip, self).getViewModel()

    def _onLoading(self):
        super(PrimeTimeScheduleTooltip, self)._onLoading()
        self.__updateData()

    def __updateData(self, *_):
        now = time_utils.getCurrentLocalServerTimestamp()
        serversPeriods = self.__comp7Controller.getPrimeTimesForDay(now, groupIdentical=False)
        serverModels = []
        for serverName in natsorted(serversPeriods.keys()):
            serverModel = PrimeTimeServerModel()
            serverModel.setName(serverName)
            periodModels = []
            for periodStart, periodEnd in serversPeriods[serverName]:
                periodModel = PrimeTimeServerPeriodModel()
                periodModel.setStartTime(int(periodStart))
                periodModel.setEndTime(int(periodEnd))
                periodModels.append(periodModel)

            fillViewModelsArray(periodModels, serverModel.getPeriods())
            serverModels.append(serverModel)

        with self.viewModel.transaction() as (vm):
            vm.setIsAllServersUnavailable(not self.__comp7Controller.hasAvailablePrimeTimeServers())
            fillViewModelsArray(serverModels, vm.getServers())