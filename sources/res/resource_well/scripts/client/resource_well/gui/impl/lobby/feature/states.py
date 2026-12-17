from __future__ import absolute_import
from typing import Optional
import BigWorld
from frameworks_common.state_machine import StateFlags
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.Scaleform.daapi.view.lobby.vehicle_preview.states import VehiclePreviewState as BaseVehiclePreviewState
from gui.Scaleform.framework.entities.View import ViewKey
from gui.impl import backport
from gui.impl.gen import R
from gui.impl.lobby.hangar.states import HangarState
from gui.impl.lobby.vehicle_hub.states import OverviewState, VehicleHubState
from gui.lobby_state_machine.lobby_state_machine import LobbyStateMachine
from gui.lobby_state_machine.states import SubScopeSubLayerState, LobbyStateDescription, ViewLobbyState
from helpers import dependency
from resource_well.gui.shared.event_dispatcher import openInfoPageScreen
from skeletons.gui.shared.utils import IHangarSpace

def registerStates(machine):
    machine.addState(ProgressionState())
    machine.addState(ProgressionCompletedState())
    machine.addState(VehiclePreviewState())


def registerTransitions(machine):
    from gui.Scaleform.daapi.view.lobby.store.browser.states import ShopState
    hangar = machine.getStateByCls(HangarState)
    progressionState = machine.getStateByCls(ProgressionState)
    completedState = machine.getStateByCls(ProgressionCompletedState)
    progressionState.addNavigationTransition(completedState)
    machine.addNavigationTransitionFromParent(completedState)
    machine.addNavigationTransitionFromParent(progressionState)
    vehiclePreviewState = machine.getStateByCls(VehiclePreviewState)
    progressionState.addNavigationTransition(vehiclePreviewState, record=True)
    progressionState.addNavigationTransition(machine.getStateByCls(OverviewState), record=True)
    machine.getStateByCls(VehicleHubState).addNavigationTransition(progressionState)
    hangar.addNavigationTransition(progressionState)
    hangar.addNavigationTransition(completedState)
    shop = machine.getStateByCls(ShopState)
    shop.addNavigationTransition(progressionState, record=True)
    shop.addNavigationTransition(completedState, record=True)


class BaseProgressionState(ViewLobbyState):
    __hangarSpace = dependency.descriptor(IHangarSpace)

    def __init__(self, flags=StateFlags.UNDEFINED):
        super(BaseProgressionState, self).__init__(flags=flags)
        self.__isWorldDrawDisabled = False

    def _onEntered(self, event):
        super(BaseProgressionState, self)._onEntered(event)
        if self.__hangarSpace.spaceInited and not self.__hangarSpace.isModelLoaded and BigWorld.worldDrawEnabled():
            BigWorld.worldDrawEnabled(False)
            self.__isWorldDrawDisabled = True

    def _onExited(self):
        if self.__isWorldDrawDisabled:
            self.__isWorldDrawDisabled = False
            BigWorld.worldDrawEnabled(True)
        super(BaseProgressionState, self)._onExited()

    def getBackNavigationDescription(self, params):
        return backport.text(R.strings.resource_well.mainView.navbar.backBtn())

    def getNavigationDescription(self):
        return LobbyStateDescription(title=backport.text(R.strings.resource_well.mainView.navbar.title()), infos=(
         LobbyStateDescription.Info(type=LobbyStateDescription.Info.Type.INFO, onMoreInfoRequested=openInfoPageScreen, tooltipBody=backport.text(R.strings.resource_well.tooltips.mainView.info_tip.body())),))


@SubScopeSubLayerState.parentOf
class ProgressionState(BaseProgressionState):
    STATE_ID = 'resourceWell/progression'
    VIEW_KEY = ViewKey(VIEW_ALIAS.RESOURCE_WELL_PROGRESSION)


@SubScopeSubLayerState.parentOf
class ProgressionCompletedState(BaseProgressionState):
    STATE_ID = 'resourceWell/completed'
    VIEW_KEY = ViewKey(VIEW_ALIAS.RESOURCE_WELL_COMPLETED_PROGRESSION)


@SubScopeSubLayerState.parentOf
class VehiclePreviewState(BaseVehiclePreviewState):
    STATE_ID = VIEW_ALIAS.RESOURCE_WELL_VEHICLE_PREVIEW
    VIEW_KEY = ViewKey(VIEW_ALIAS.RESOURCE_WELL_VEHICLE_PREVIEW)

    def _getViewLoadCtx(self, event):
        params = super(VehiclePreviewState, self)._getViewLoadCtx(event)
        params['ctx'].update({'rewardID': event.params.get('rewardID', None), 
           'numberStyle': event.params.get('numberStyle', None)})
        return params

    def getNavigationDescription(self):
        return LobbyStateDescription(title=backport.text(R.strings.pages.titles.vehicle_hub()))