from __future__ import absolute_import
import typing
from frameworks.wulf import WindowFlags
from gui.app_loader import settings as app_settings
from gui.impl.battle.random.hud import RandomHUDView
from gui.impl.gen import R
from gui.impl.gen.view_models.views.battle.shared.hud_view_model import HudViewModel
from gui.impl.pub import WindowImpl
from gui.impl.pub.view_component import ViewComponent
from gui.Scaleform.daapi.settings.views import BattleSharedLayoutType
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from typing import Any

class HotNColdHudView(RandomHUDView):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, *args, **kwargs):
        ViewComponent.__init__(self, R.views.hot_n_cold.mono.battle_hud.main(), model=HudViewModel, *args, **kwargs)

    def _getChildComponents(self):
        return super(HotNColdHudView, self)._getChildComponents() + (
         R.aliases.hot_n_cold.battle.hot_n_cold_state(),)

    def _getEvents(self):
        return super(HotNColdHudView, self)._getEvents() + (
         (
          self.__sessionProvider.onBattleSessionStart, self.__onBattleSessionStart),)

    def __onBattleSessionStart(self):
        for posId in self._getChildComponents():
            if self.getChildByPosId(posId) is None:
                self._constructChild(posId)

        return


class HotNColdHudWindow(WindowImpl):

    def __init__(self, layer, **kwargs):
        super(HotNColdHudWindow, self).__init__(content=HotNColdHudView(sharedLayoutId=self.gui.layoutManager.getLayoutByName(app_settings.APP_NAME_SPACE.SF_BATTLE, BattleSharedLayoutType.CROSSHAIR)), wndFlags=(WindowFlags.WINDOW | WindowFlags.WINDOW_FULLSCREEN), layer=layer, **kwargs)