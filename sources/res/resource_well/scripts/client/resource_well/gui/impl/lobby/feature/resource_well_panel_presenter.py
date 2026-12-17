from __future__ import absolute_import
import typing
from collections import namedtuple
import SoundGroups
from frameworks.wulf import ViewStatus
from gui.Scaleform.lobby_entry import getLobbyStateMachine
from gui.impl.lobby.vehicle_hub.vehicle_hub_feature_presenter import VehicleHubFeaturePresenter
from gui.shared import EVENT_BUS_SCOPE
from gui.shared.event_dispatcher import showHangar
from helpers import dependency
from resource_well.gui.feature.resource_well_helpers import fillWellPanelModel, getResourcesLoadingRewardID
from resource_well.gui.impl.gen.view_models.views.lobby.well_panel_model import WellPanelModel
from resource_well.gui.impl.lobby.feature.sounds import RESOURCE_WELL_PREVIEW_SOUND_SPACE, SOUNDS
from resource_well.gui.impl.lobby.feature.states import ProgressionState
from resource_well.gui.shared import events
from resource_well.gui.shared.event_dispatcher import showResourcesLoadingWindow
from skeletons.gui.resource_well import IResourceWellController
if typing.TYPE_CHECKING:
    from typing import Optional
ResourceWellHubCtx = namedtuple('ResourceWellHubCtx', ('rewardID', ))

class ResourceWellPanelPresenter(VehicleHubFeaturePresenter[WellPanelModel]):
    PLUGIN_PATH = WellPanelModel.PATH
    _FEATURE_CTX_CLS = ResourceWellHubCtx
    __resourceWell = dependency.descriptor(IResourceWellController)

    def __init__(self):
        super(ResourceWellPanelPresenter, self).__init__(model=WellPanelModel, enabled=False)
        self.__rewardID = None
        return

    @classmethod
    def getSoundSpace(cls, vhCtx):
        if cls.getOwnCtx(vhCtx) is None:
            return
        else:
            return RESOURCE_WELL_PREVIEW_SOUND_SPACE

    @property
    def viewModel(self):
        return super(ResourceWellPanelPresenter, self).getViewModel()

    def setVehicleHubCtx(self, vhCtx):
        wasActive = self.__rewardID is not None
        featureCtx = self.getOwnCtx(vhCtx)
        self.__rewardID = featureCtx.rewardID if featureCtx is not None else None
        if self.__rewardID is None:
            if wasActive:
                self.__resourceWell.stopNumberRequesters()
                self._unsubscribe()
                self.setEnabled(False)
            return
        if not wasActive:
            self.__resourceWell.startNumberRequesters()
            isLoaded = self.viewStatus in (ViewStatus.LOADING, ViewStatus.LOADED)
            self.setEnabled(True)
            if not isLoaded:
                return
            self._subscribe()
        self.__updateModel()
        return

    def _onLoading(self, *args, **kwargs):
        super(ResourceWellPanelPresenter, self)._onLoading(*args, **kwargs)
        self.__updateModel()

    def _finalize(self):
        if self.__rewardID is not None and not self.__isGoingToProgression():
            self.__resourceWell.stopNumberRequesters()
        self.__rewardID = None
        super(ResourceWellPanelPresenter, self)._finalize()
        return

    def _getEvents(self):
        return super(ResourceWellPanelPresenter, self)._getEvents() + (
         (
          self.viewModel.onAction, self.__onAction),
         (
          self.__resourceWell.onNumberRequesterUpdated, self.__updateModel),
         (
          self.__resourceWell.onEventUpdated, self.__onEventStateUpdated),
         (
          self.__resourceWell.onSettingsChanged, self.__onEventStateUpdated))

    def _getListeners(self):
        return super(ResourceWellPanelPresenter, self)._getListeners() + (
         (
          events.ResourceWellLoadingViewEvent.LOAD, self.__onLoadingViewOpened, EVENT_BUS_SCOPE.LOBBY),
         (
          events.ResourceWellLoadingViewEvent.DESTROY, self.__onLoadingViewClosed, EVENT_BUS_SCOPE.LOBBY))

    def __updateModel(self):
        with self.viewModel.transaction() as (model):
            fillWellPanelModel(model, self.__rewardID)

    def __onEventStateUpdated(self):
        if not self.__resourceWell.isActive():
            showHangar()
            return
        self.__updateModel()

    def __onAction(self):
        rewardID = getResourcesLoadingRewardID(self.__rewardID)
        showResourcesLoadingWindow(rewardID, stopRequesterInDestroy=False)

    def __onLoadingViewOpened(self, *_):
        SoundGroups.g_instance.playSound2D(SOUNDS.PREVIEW_EXIT)

    def __onLoadingViewClosed(self, *_):
        SoundGroups.g_instance.playSound2D(SOUNDS.PREVIEW_ENTER)

    @staticmethod
    def __isGoingToProgression():
        lsm = getLobbyStateMachine()
        return lsm is not None and isinstance(lsm.visibleState, ProgressionState)