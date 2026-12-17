from __future__ import absolute_import
from frameworks.wulf import ViewFlags, ViewSettings, WindowFlags, WindowLayer
from gui.impl.gen import R
from gui.impl.pub.lobby_window import LobbyWindow
from gui.shared import g_eventBus, events
from last_stand.gui.impl.gen.view_models.views.lobby.welcome_screen_view_model import WelcomeScreenViewModel
from last_stand.gui.impl.lobby.base_view import BaseView
from last_stand.gui.ls_account_settings import AccountSettingsKeys, setSettings
from last_stand.gui.sounds import playSound
from last_stand.gui.sounds.sound_constants import META_INTRO_ENTER, META_INTRO_EXIT

class WelcomeScreenView(BaseView):
    __slots__ = ('__isDebug', )

    def __init__(self, isDebug=False):
        settings = ViewSettings(R.views.last_stand.mono.lobby.welcome_screen(), ViewFlags.VIEW, WelcomeScreenViewModel())
        super(WelcomeScreenView, self).__init__(settings)
        self.__isDebug = isDebug

    @property
    def viewModel(self):
        return super(WelcomeScreenView, self).getViewModel()

    def _initialize(self, *args, **kwargs):
        super(WelcomeScreenView, self)._initialize(*args, **kwargs)
        playSound(META_INTRO_ENTER)
        if self.__isDebug:
            self.viewModel.setIsReadyToShow(True)

    def _finalize(self):
        playSound(META_INTRO_EXIT)
        super(WelcomeScreenView, self)._finalize()

    def _subscribe(self):
        super(WelcomeScreenView, self)._subscribe()
        g_eventBus.addListener(events.ViewReadyEvent.VIEW_READY, self.__onViewReady)

    def _unsubscribe(self):
        g_eventBus.removeListener(events.ViewReadyEvent.VIEW_READY, self.__onViewReady)
        super(WelcomeScreenView, self)._unsubscribe()

    def _getEvents(self):
        return [
         (
          self.viewModel.onClose, self._onClose)]

    def _onClose(self):
        setSettings(AccountSettingsKeys.WELCOME_SCREEN_SHOWED, True)
        super(WelcomeScreenView, self)._onClose()

    def __onViewReady(self, event):
        if event.viewID == R.views.last_stand.mono.lobby.hangar():
            self.viewModel.setIsReadyToShow(True)


class WelcomeScreenWindow(LobbyWindow):

    def __init__(self, parent=None, isDebug=False):
        super(WelcomeScreenWindow, self).__init__(wndFlags=WindowFlags.WINDOW_FULLSCREEN, content=WelcomeScreenView(isDebug=isDebug), parent=parent, layer=WindowLayer.TOP_WINDOW)