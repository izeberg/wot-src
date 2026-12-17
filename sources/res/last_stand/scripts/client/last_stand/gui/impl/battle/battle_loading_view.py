from __future__ import absolute_import
import logging
from frameworks.wulf import ViewSettings, WindowFlags, WindowLayer
from gui.battle_control import avatar_getter
from gui.battle_control.arena_info.interfaces import IArenaLoadController
from gui.impl.wrappers.function_helpers import replaceNoneKwargsModel
from last_stand.gui.impl.gen.view_models.views.battle.event_loading_view_model import EventLoadingViewModel
from last_stand_common.last_stand_constants import ARENA_BONUS_TYPE_TO_LEVEL
from helpers import dependency
from gui.impl.pub import ViewImpl, WindowImpl
from gui.impl.gen import R
from skeletons.gui.battle_session import IBattleSessionProvider
_logger = logging.getLogger(__name__)

class BattleLoadingView(ViewImpl, IArenaLoadController):
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, layoutID):
        settings = ViewSettings(layoutID=layoutID, model=EventLoadingViewModel())
        super(BattleLoadingView, self).__init__(settings)

    def updateSpaceLoadProgress(self, progress):
        self.__updateProgress(progress)

    def _subscribe(self):
        super(BattleLoadingView, self)._subscribe()
        self.sessionProvider.addArenaCtrl(self)

    def _unsubscribe(self):
        super(BattleLoadingView, self)._unsubscribe()
        self.sessionProvider.removeArenaCtrl(self)

    def _onLoading(self, *args, **kwargs):
        super(BattleLoadingView, self)._onLoading(*args, **kwargs)
        self.__updateProgress(0)
        self.__fillViewModel()

    @replaceNoneKwargsModel
    def __fillViewModel(self, model=None):
        arena = avatar_getter.getArena()
        if arena:
            model.setArenaGeometryName(arena.arenaType.geometryName)
            model.setDifficultyLevel(ARENA_BONUS_TYPE_TO_LEVEL.get(arena.bonusType, 1))

    @replaceNoneKwargsModel
    def __updateProgress(self, progress, model=None):
        model.setCurrentProgress(int(progress * 100))


class BattleLoadingWindow(WindowImpl):
    __slots__ = ()
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, parent=None):
        super(BattleLoadingWindow, self).__init__(wndFlags=WindowFlags.WINDOW_FULLSCREEN | WindowFlags.WINDOW, content=BattleLoadingView(R.views.last_stand.mono.battle.battle_loading()), layer=WindowLayer.OVERLAY, parent=parent)