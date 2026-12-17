from __future__ import absolute_import
import logging, BigWorld
from constants import REQUEST_COOLDOWN, ARENA_PERIOD
from PlayerEvents import g_playerEvents
from gui.shared import g_eventBus
from gui.shared.event_bus import EVENT_BUS_SCOPE
from gui.impl.gen import R
from gui.app_loader.settings import APP_NAME_SPACE
from gui.impl.pub.view_component import ViewComponent
from last_stand.gui.shared.events import BattleCarouselEvent
from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicle_info_presenter import LSVehiclesInfoPresenter
from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicle_statistics_presenter import LSVehiclesStatisticsPresenter
from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicle_playlists_presenter import LSVehiclePlaylistsPresenter
from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicle_filters_presenter import LSVehicleFiltersDataProvider
from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicles_filter_component import LSVehiclesFilterComponent
from last_stand.gui.impl.battle.vehicles_data_providers.ls_vehicle_filter import LSBattleCarouselFilter
from last_stand.gui.impl.gen.view_models.views.battle.carousel_widget_view_model import CarouselWidgetViewModel
from helpers import dependency
from items import vehicles
from skeletons.gui.app_loader import IAppLoader
from skeletons.gui.battle_session import IBattleSessionProvider
from skeletons.gui.game_control import IVehiclePlaylistsController
_logger = logging.getLogger(__name__)

class CarouselWidgetView(ViewComponent):
    _appLoader = dependency.descriptor(IAppLoader)
    _sessionProvider = dependency.descriptor(IBattleSessionProvider)
    _vehiclePlaylistsCtrl = dependency.descriptor(IVehiclePlaylistsController)

    def __init__(self):
        super(CarouselWidgetView, self).__init__(self.getLayoutId(), CarouselWidgetViewModel)
        self.__vehicleFilter = LSVehiclesFilterComponent()
        self.__carouselFilter = LSBattleCarouselFilter()
        self.__carouselFilter.setDisabledUpdateCriteries(True)
        self.__cooldownCallback = None
        self._vehiclePlaylistsCtrl.initPlayLists()
        return

    @property
    def viewModel(self):
        return super(CarouselWidgetView, self).getViewModel()

    @classmethod
    def getLayoutId(cls):
        return R.views.last_stand.mono.battle.carousel_widget()

    @property
    def prebattleCtrl(self):
        return self._sessionProvider.dynamic.prebattleSetup

    @property
    def _battleApp(self):
        return self._appLoader.getApp(APP_NAME_SPACE.SF_BATTLE)

    def _initialize(self):
        super(CarouselWidgetView, self)._initialize()
        self.__vehicleFilter.initialize()
        self._battleApp.enterGuiControlMode(self.getLayoutId(), cursorVisible=True, enableAiming=False)
        self.__updateSelectedModel()
        periodCtrl = self._sessionProvider.shared.arenaPeriod
        if periodCtrl.getPeriod() == ARENA_PERIOD.WAITING:
            self.viewModel.setIsLocked(True)

    def _finalize(self):
        self.__resetCooldown()
        self.__vehicleFilter.destroy()
        self.__vehicleFilter = None
        self.__carouselFilter = None
        self._battleApp.leaveGuiControlMode(self.getLayoutId())
        super(CarouselWidgetView, self)._finalize()
        return

    def _getChildComponents(self):
        coreRandom = R.aliases.hangar.shared
        return {coreRandom.VehiclesInfo(): lambda : LSVehiclesInfoPresenter(self.__vehicleFilter), 
           coreRandom.VehicleFilters(): lambda : LSVehicleFiltersDataProvider(self.__carouselFilter), 
           coreRandom.VehiclePlaylists(): LSVehiclePlaylistsPresenter, 
           coreRandom.VehiclesStatistics(): lambda : LSVehiclesStatisticsPresenter(self.__vehicleFilter)}

    def _getEvents(self):
        return (
         (
          self.viewModel.onConfirmSelection, self.__onConfirmSelection),
         (
          self.viewModel.onSelect, self.__onSelectVehicle),
         (
          self.viewModel.onOverScene, self.__onOverScene),
         (
          self.viewModel.onMoveSpace, self.__onMoveSpace),
         (
          self.viewModel.onDragStateChange, self.__onDragStateChange),
         (
          self.viewModel.onCarouselHeightChange, self.__onCarouselHeightChange),
         (
          self.viewModel.onFilterSearchFieldFocus, self.__onFilterSearchFieldFocus),
         (
          self.viewModel.onFilterSearchFieldBlur, self.__onFilterSearchFieldBlur),
         (
          g_playerEvents.onArenaPeriodChange, self.__onArenaPeriodChange))

    def _subscribe(self):
        super(CarouselWidgetView, self)._subscribe()
        if self.prebattleCtrl:
            self.prebattleCtrl.onVehicleChanged += self.__onVehicleChanged

    def _unsubscribe(self):
        if self.prebattleCtrl:
            self.prebattleCtrl.onVehicleChanged -= self.__onVehicleChanged
        super(CarouselWidgetView, self)._unsubscribe()

    def __onOverScene(self, kwargs):
        g_eventBus.handleEvent(BattleCarouselEvent(BattleCarouselEvent.CURSOR_OVER_SCENE, ctx={'isOver3dScene': bool(kwargs.get('isOver3dScene'))}), scope=EVENT_BUS_SCOPE.BATTLE)

    def __onMoveSpace(self, kwargs):
        if kwargs is None:
            return
        else:
            g_eventBus.handleEvent(BattleCarouselEvent(BattleCarouselEvent.MOUSE_MOVE, ctx=kwargs), scope=EVENT_BUS_SCOPE.BATTLE)
            return

    def __onDragStateChange(self, args):
        g_eventBus.handleEvent(BattleCarouselEvent(BattleCarouselEvent.DRAG_STATE_CHANGE, ctx={'isDragging': bool(args.get('isDragging'))}), scope=EVENT_BUS_SCOPE.BATTLE)

    def __onConfirmSelection(self):
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.confirmVehicleSelection()
        self.destroy()
        return

    def __onVehicleChanged(self, _):
        self.__updateSelectedModel()

    def __onCarouselHeightChange(self, args):
        g_eventBus.handleEvent(BattleCarouselEvent(BattleCarouselEvent.UPDATE_CAROUSEL_HEIGHT, ctx={'height': int(args.get('height'))}), scope=EVENT_BUS_SCOPE.BATTLE)

    def __onFilterSearchFieldFocus(self):
        g_eventBus.handleEvent(BattleCarouselEvent(BattleCarouselEvent.FILTER_IN_FOCUS), scope=EVENT_BUS_SCOPE.BATTLE)

    def __onFilterSearchFieldBlur(self):
        g_eventBus.handleEvent(BattleCarouselEvent(BattleCarouselEvent.FILTER_OUT_OF_FOCUS), scope=EVENT_BUS_SCOPE.BATTLE)

    def __isSelectionInCooldown(self):
        return self.__cooldownCallback is not None

    def __onSelectVehicle(self, veh):
        if self.__isSelectionInCooldown():
            return
        else:
            compDescr = int(veh['id'])
            if self.prebattleCtrl is not None:
                self.prebattleCtrl.chooseVehicle(compDescr)
                self.__startCooldown()
            return

    def __updateSelectedModel(self):
        currVehicle = None
        if self.prebattleCtrl:
            currVehicle = self.prebattleCtrl.getCurrentVehicleInfo()
        if currVehicle:
            with self.viewModel as (model):
                intCD = vehicles.getVehicleType(currVehicle['compDescr']).compactDescr
                model.setCurrentVehicleInventoryId(intCD)
                model.setCurrentVehicleIntCD(intCD)
        else:
            self.viewModel.setCurrentVehicleInventoryId(CarouselWidgetViewModel.NO_VEHICLE_ID)
            self.viewModel.setCurrentVehicleIntCD(CarouselWidgetViewModel.NO_VEHICLE_ID)
        return

    def __startCooldown(self):
        self.__resetCooldown()
        self.__cooldownCallback = BigWorld.callback(REQUEST_COOLDOWN.VEHICLE_IN_BATTLE_SWITCH, self.__onCooldownExpired)
        self.viewModel.setIsLocked(True)

    def __onCooldownExpired(self):
        self.__resetCooldown()
        self.viewModel.setIsLocked(False)

    def __resetCooldown(self):
        if self.__cooldownCallback is not None:
            BigWorld.cancelCallback(self.__cooldownCallback)
            self.__cooldownCallback = None
        return

    def __onArenaPeriodChange(self, period, periodEndTime, periodLength, periodAdditionalInfo):
        if self.viewModel is not None:
            self.viewModel.setIsLocked(period == ARENA_PERIOD.WAITING)
        return