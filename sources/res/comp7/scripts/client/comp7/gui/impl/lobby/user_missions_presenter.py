from __future__ import absolute_import
from comp7.gui.Scaleform.genConsts.COMP7_HANGAR_ALIASES import COMP7_HANGAR_ALIASES
from comp7.gui.impl.gen.view_models.views.lobby.hangar.comp7_user_missions_widget_model import Comp7UserMissionsWidgetModel
from comp7.gui.impl.lobby.comp7_helpers import comp7_shared
from comp7.gui.impl.lobby.entry_point_presenter import EntryPointPresenter
from comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl import Comp7OverlapCtrlMixin
from comp7.gui.impl.lobby.weekly_quests_widget_presenter import WeeklyQuestsWidgetPresenter
from gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter import BattlePassPresenter
from gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter import EventBannersPresenter
from gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter import QuestsPresenter
from gui.impl.gen import R
from gui.impl.lobby.hangar.presenters.user_missions_presenter import UserMissionsPresenter
from helpers import dependency
from skeletons.gui.game_control import IComp7Controller

class _BattlePassPresenter(BattlePassPresenter, Comp7OverlapCtrlMixin):
    pass


class _QuestsPresenter(QuestsPresenter, Comp7OverlapCtrlMixin):
    pass


class _EventBannersPresenter(EventBannersPresenter, Comp7OverlapCtrlMixin):
    __ALLOWED_EVENT_IDS = (
     COMP7_HANGAR_ALIASES.COMP7_OLS_ENTRY_POINT,)

    def _getEventEntries(self):
        allEventEntries = super(_EventBannersPresenter, self)._getEventEntries()
        return [ event for event in allEventEntries if event.id in self.__ALLOWED_EVENT_IDS ]


class Comp7UserMissionsPresenter(UserMissionsPresenter):
    __comp7Controller = dependency.descriptor(IComp7Controller)
    _CHILDREN = {R.aliases.user_missions.hangarWidget.BattlePass(): _BattlePassPresenter, 
       R.aliases.user_missions.hangarWidget.Events(): _EventBannersPresenter, 
       R.aliases.user_missions.hangarWidget.Quests(): _QuestsPresenter}

    def __init__(self):
        super(Comp7UserMissionsPresenter, self).__init__(model=Comp7UserMissionsWidgetModel)

    def _getChildComponents(self):
        return {R.aliases.comp7.shared.EntryPoint(): EntryPointPresenter, 
           R.aliases.comp7.shared.WeeklyQuestsWidget(): WeeklyQuestsWidgetPresenter}

    def _onLoading(self, *args, **kwargs):
        super(Comp7UserMissionsPresenter, self)._onLoading(*args, **kwargs)
        self._updateData()

    def _getEvents(self):
        return super(Comp7UserMissionsPresenter, self)._getEvents() + (
         (
          self.__comp7Controller.onStatusUpdated, self._updateData),
         (
          self.__comp7Controller.onModeConfigChanged, self._updateData))

    def _updateData(self, *_, **__):
        self.viewModel.setIsSeasonEnd(comp7_shared.isSeasonEnd())