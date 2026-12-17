from __future__ import absolute_import
import typing, BigWorld
from AvatarInputHandler import aih_global_binding
from gui.battle_control.controllers.spectator_ctrl import SPECTATOR_MODE
from gui.impl.gen.view_models.views.battle.shared.camera_state_model import CameraStateModel, KillCamState, SpectatorMode
from gui.impl.pub.view_component import ViewComponent
from gui.shared.events import DeathCamEvent
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.kill_cam_ctrl import KillCameraController
    from gui.battle_control.controllers.spectator_ctrl import SpectatorViewController
_KILL_CAM_STATE = {DeathCamEvent.State.NONE: KillCamState.NONE, DeathCamEvent.State.INACTIVE: KillCamState.INACTIVE, 
   DeathCamEvent.State.PREPARING: KillCamState.PREPARING, 
   DeathCamEvent.State.STARTING: KillCamState.STARTING, 
   DeathCamEvent.State.ACTIVE: KillCamState.ACTIVE, 
   DeathCamEvent.State.PAUSE: KillCamState.PAUSE, 
   DeathCamEvent.State.RESUME: KillCamState.RESUME, 
   DeathCamEvent.State.ENDING: KillCamState.ENDING, 
   DeathCamEvent.State.FINISHED: KillCamState.FINISHED}
_SPECTATOR_MODE = {SPECTATOR_MODE.NONE: SpectatorMode.NONE, 
   SPECTATOR_MODE.FOLLOW: SpectatorMode.FOLLOW, 
   SPECTATOR_MODE.FREECAM: SpectatorMode.FREECAM}

class CameraStatePresenter(ViewComponent):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    __ctrlModeName = aih_global_binding.bindRO(aih_global_binding.BINDING_ID.CTRL_MODE_NAME)

    def __init__(self):
        super(CameraStatePresenter, self).__init__(model=CameraStateModel)

    @property
    def viewModel(self):
        return super(CameraStatePresenter, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(CameraStatePresenter, self)._onLoading(*args, **kwargs)
        aih_global_binding.subscribe(aih_global_binding.BINDING_ID.CTRL_MODE_NAME, self.__onCtrlModeChanged)
        with self.viewModel as (model):
            model.setCtrlMode(self.__ctrlModeName or '')
            model.setIsSimplifiedKillCam(self.__isSimplifiedKillCam())
            killCamCtrl = self.__getKillCamCtrl()
            if killCamCtrl is not None and killCamCtrl.killCtrlState is not None:
                model.setKillCamState(self.__getKillCamState(killCamCtrl.killCtrlState))
            spectatorCtrl = self.__getSpectatorCtrl()
            if spectatorCtrl is not None:
                model.setSpectatorMode(self.__getSpectatorMode(spectatorCtrl.spectatorViewMode))
        return

    def _finalize(self):
        aih_global_binding.unsubscribe(aih_global_binding.BINDING_ID.CTRL_MODE_NAME, self.__onCtrlModeChanged)
        super(CameraStatePresenter, self)._finalize()

    def _getEvents(self):
        events = ()
        killCamCtrl = self.__getKillCamCtrl()
        if killCamCtrl is not None:
            events += (
             (
              killCamCtrl.onKillCamModeStateChanged, self.__onKillCamModeStateChanged),)
        spectatorCtrl = self.__getSpectatorCtrl()
        if spectatorCtrl is not None:
            events += (
             (
              spectatorCtrl.onSpectatorViewModeChanged, self.__onSpectatorViewModeChanged),)
        return events

    def __getKillCamCtrl(self):
        return self.__sessionProvider.shared.killCamCtrl

    def __getSpectatorCtrl(self):
        return self.__sessionProvider.shared.spectator

    def __onCtrlModeChanged(self, ctrlMode):
        self.viewModel.setCtrlMode(ctrlMode or '')

    def __onKillCamModeStateChanged(self, state, *_):
        with self.viewModel as (model):
            model.setKillCamState(self.__getKillCamState(state))
            model.setIsSimplifiedKillCam(self.__isSimplifiedKillCam())

    def __onSpectatorViewModeChanged(self, mode):
        self.viewModel.setSpectatorMode(self.__getSpectatorMode(mode))

    @staticmethod
    def __isSimplifiedKillCam():
        avatar = BigWorld.player()
        return avatar is not None and avatar.isSimpleDeathCam()

    @staticmethod
    def __getKillCamState(state):
        return _KILL_CAM_STATE.get(state, KillCamState.NONE)

    @staticmethod
    def __getSpectatorMode(mode):
        return _SPECTATOR_MODE.get(mode, SpectatorMode.NONE)