from __future__ import absolute_import
from frameworks.wulf import ViewFlags, ViewSettings
from gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelWellMeta import VehiclePreviewBottomPanelWellMeta
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from helpers import dependency
from resource_well.gui.feature.resource_well_helpers import fillWellPanelModel, getResourcesLoadingRewardID
from resource_well.gui.impl.gen.view_models.views.lobby.well_panel_model import WellPanelModel
from resource_well.gui.shared.event_dispatcher import showResourcesLoadingWindow
from skeletons.gui.resource_well import IResourceWellController

class VehiclePreviewBottomPanel(VehiclePreviewBottomPanelWellMeta):

    def __init__(self):
        super(VehiclePreviewBottomPanel, self).__init__()
        self.__view = None
        return

    def _makeInjectView(self, *args):
        self.__view = _BottomPanelView()
        return self.__view

    def setRewardID(self, rewardID):
        self.__view.setRewardID(rewardID)


class _BottomPanelView(ViewImpl):
    __resourceWell = dependency.descriptor(IResourceWellController)

    def __init__(self):
        settings = ViewSettings(R.views.resource_well.mono.lobby.vehicle_preview_bottom_panel(), flags=ViewFlags.VIEW, model=WellPanelModel())
        super(_BottomPanelView, self).__init__(settings)
        self.__rewardID = None
        self.__vehicle = None
        return

    @property
    def viewModel(self):
        return super(_BottomPanelView, self).getViewModel()

    def setRewardID(self, rewardID):
        self.__rewardID = rewardID
        self.__vehicle = self.__resourceWell.getRewardVehicle(self.__rewardID)

    def _onLoaded(self, *args, **kwargs):
        super(_BottomPanelView, self)._onLoaded(*args, **kwargs)
        self.__updateModel()

    def _getEvents(self):
        return (
         (
          self.viewModel.onAction, self.__showResourcesLoading),
         (
          self.__resourceWell.onNumberRequesterUpdated, self.__onNumberRequesterUpdated))

    def __showResourcesLoading(self):
        showResourcesLoadingWindow(getResourcesLoadingRewardID(self.__rewardID))

    def __updateModel(self):
        with self.viewModel.transaction() as (model):
            fillWellPanelModel(model, self.__rewardID, self.__vehicle)

    def __onNumberRequesterUpdated(self):
        self.__updateModel()