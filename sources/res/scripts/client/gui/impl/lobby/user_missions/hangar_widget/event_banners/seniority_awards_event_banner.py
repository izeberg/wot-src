from __future__ import absolute_import
from account_helpers import AccountSettings
from account_helpers.AccountSettings import SeniorityAwards
from gui import SystemMessages
from gui.Scaleform.genConsts.HANGAR_ALIASES import HANGAR_ALIASES
from gui.impl import backport
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.user_missions.constants.event_banner_state import EventBannerState
from gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container import EventBannersContainer
from gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner import StandardEventBanner
from gui.impl.lobby.user_missions.hangar_widget.services import IEventsService
from gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip import SeniorityAwardsBannerTooltip
from gui.shared.event_dispatcher import showSeniorityAwards
from gui.shared.notifications import NotificationPriorityLevel
from helpers import dependency
from skeletons.gui.game_control import ISeniorityAwardsController
_INTRO_BORDER_COLOR = '#D47962'
_ACTIVE_STATES = (EventBannerState.INTRO, EventBannerState.IN_PROGRESS)

@dependency.replace_none_kwargs(ctrl=ISeniorityAwardsController)
def isSeniorityAwardsBannerAvailable(ctrl=None):
    return ctrl.isEntryPointEnabled


def showEntryPointUnavailableError():
    SystemMessages.pushMessage(text=backport.text(R.strings.system_messages.seniority_awards.entry_point_unavailable()), type=SystemMessages.SM_TYPE.ErrorSimple, priority=NotificationPriorityLevel.MEDIUM)


class SeniorityAwardsEventBanner(StandardEventBanner):
    NAME = HANGAR_ALIASES.SENIORITY_AWARDS_EVENT_BANNER
    __eventsService = dependency.descriptor(IEventsService)
    __seniorityCtrl = dependency.descriptor(ISeniorityAwardsController)

    def __init__(self):
        super(SeniorityAwardsEventBanner, self).__init__()
        self.__state = ''
        self.__playAppearAnim = False

    @property
    def bannerState(self):
        return self.__state

    @property
    def borderColor(self):
        if self.__state == EventBannerState.INTRO:
            return _INTRO_BORDER_COLOR
        return ''

    @property
    def introDescription(self):
        return self.inProgressDescription

    @property
    def inProgressDescription(self):
        description = R.strings.hangar_event_banners.event.SeniorityAwardsEventBanner
        if not self.__seniorityCtrl.isRewardReceived or self.__seniorityCtrl.isVehicleSelectionAvailable:
            return backport.text(description.rewards.description())
        return backport.text(description.coins.description())

    @property
    def title(self):
        return backport.text(R.strings.hangar_event_banners.event.SeniorityAwardsEventBanner.title())

    @property
    def playAppearAnim(self):
        return self.__playAppearAnim

    def createToolTipContent(self, event):
        return SeniorityAwardsBannerTooltip()

    def prepare(self):
        self.__state = self.__getState()
        self.__playAppearAnim = False
        if self.__state not in _ACTIVE_STATES:
            return
        if not self.__isBannerSettingSet(SeniorityAwards.IS_BANNER_FIRST_APPEARANCE_SEEN):
            self.__playAppearAnim = True
            self.__setBannerSetting(SeniorityAwards.IS_BANNER_FIRST_APPEARANCE_SEEN)

    def onClick(self):
        if self.__state == EventBannerState.INACTIVE:
            showEntryPointUnavailableError()
            return
        if self.__state not in _ACTIVE_STATES:
            return
        if self.__state == EventBannerState.INTRO:
            self.__setBannerSetting(SeniorityAwards.FIRST_BANNER_ENTERING_MADE)
        showSeniorityAwards()

    def onAppear(self):
        if self._isVisible:
            return
        super(SeniorityAwardsEventBanner, self).onAppear()
        self.__seniorityCtrl.onUpdated += self.__onUpdate
        self.__seniorityCtrl.onBalanceUpdated += self.__onUpdate
        self.__seniorityCtrl.onEntryPointUpdated += self.__onUpdate
        self.__seniorityCtrl.onVehicleSelectionChanged += self.__onUpdate

    def onDisappear(self):
        if not self._isVisible:
            return
        super(SeniorityAwardsEventBanner, self).onDisappear()
        self.__seniorityCtrl.onUpdated -= self.__onUpdate
        self.__seniorityCtrl.onBalanceUpdated -= self.__onUpdate
        self.__seniorityCtrl.onEntryPointUpdated -= self.__onUpdate
        self.__seniorityCtrl.onVehicleSelectionChanged -= self.__onUpdate

    def __onUpdate(self, *_):
        if isSeniorityAwardsBannerAvailable():
            EventBannersContainer().onBannerUpdate(self)
        else:
            self.__eventsService.updateEntries()

    def __getState(self):
        if not self.__seniorityCtrl.isEntryPointActive:
            return EventBannerState.INACTIVE
        if not self.__isBannerSettingSet(SeniorityAwards.FIRST_BANNER_ENTERING_MADE):
            return EventBannerState.INTRO
        return EventBannerState.IN_PROGRESS

    def __isBannerSettingSet(self, settingName):
        settings = AccountSettings.getSettings(SeniorityAwards.SETTINGS)
        return self.__seniorityCtrl.config.eventPrefix in settings.get(settingName, set())

    def __setBannerSetting(self, settingName):
        settings = AccountSettings.getSettings(SeniorityAwards.SETTINGS)
        settings[settingName].add(self.__seniorityCtrl.config.eventPrefix)
        AccountSettings.setSettings(SeniorityAwards.SETTINGS, settings)