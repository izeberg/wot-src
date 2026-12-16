from __future__ import absolute_import
import logging, typing
from gui.impl import backport
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.user_missions.constants.event_banner_state import EventBannerState
from gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container import EventBannersContainer
from gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner import StandardEventBanner
from gui.impl.lobby.user_missions.hangar_widget.services import IEventsService
from gui.lootbox_system.base.common import Views, ViewID
from gui.shared.utils.scheduled_notifications import Notifiable, SimpleNotifier
from helpers import dependency
from helpers.time_utils import ONE_HOUR, getServerUTCTime
from skeletons.gui.game_control import ILootBoxSystemController
if typing.TYPE_CHECKING:
    from typing import Tuple
RETRO_HO_LB_ENTRY_POINT = 'retro_ho_lb'
RETRO_HO_LB_EVENT_NAME = 'retro_ho'
RETRO_HO_LB_INTRO_SEEN = 'retroHoLbBannerIntroSeen'
RETRO_HO_LB_APPEAR_ANIMATION_SHOWN = 'retroHoLbBannerAppearAnimationShown'
_INTRO_BORDER_COLOR = '#8FCFFF'
_SHOW_TIMER_BEFORE_END = 24 * ONE_HOUR
_ACTIVE_STATES = (EventBannerState.INTRO, EventBannerState.IN_PROGRESS)
_logger = logging.getLogger(__name__)

@dependency.replace_none_kwargs(eventsService=IEventsService, lootBoxes=ILootBoxSystemController)
def isRetroHoLbBannerAvailable(eventsService=None, lootBoxes=None):
    entry = eventsService.getEntryData(RETRO_HO_LB_ENTRY_POINT)
    if entry is None or not entry.isValidDateForCreation():
        return False
    return lootBoxes.isAvailable(RETRO_HO_LB_EVENT_NAME)


class RetroHoLbEventBanner(Notifiable, StandardEventBanner):
    NAME = RETRO_HO_LB_ENTRY_POINT
    __eventsService = dependency.descriptor(IEventsService)
    __lootBoxes = dependency.descriptor(ILootBoxSystemController)

    def __init__(self):
        super(RetroHoLbEventBanner, self).__init__()
        self.__state = EventBannerState.IN_PROGRESS
        self.__timerValue = 0
        self.__startDate = 0
        self.__endDate = 0
        self.addNotificator(SimpleNotifier(self.__getTimeToUpdate, self.__onUpdate))

    @property
    def bannerState(self):
        return self.__state

    @property
    def borderColor(self):
        if self.__state != EventBannerState.INTRO or self.__isEndingSoon():
            return ''
        return _INTRO_BORDER_COLOR

    @property
    def showTimerBeforeEventEnd(self):
        return _SHOW_TIMER_BEFORE_END

    @property
    def title(self):
        return backport.text(R.strings.hangar_event_banners.event.retro_ho_lb.title())

    @property
    def introDescription(self):
        return backport.text(R.strings.hangar_event_banners.event.retro_ho_lb.intro.description())

    @property
    def inProgressDescription(self):
        return backport.text(R.strings.hangar_event_banners.event.retro_ho_lb.inProgress.description())

    @property
    def timerValue(self):
        return self.__timerValue

    @property
    def eventStartDate(self):
        return self.__startDate

    @property
    def eventEndDate(self):
        return self.__endDate

    @property
    def playAppearAnim(self):
        return not self.__lootBoxes.getSetting(RETRO_HO_LB_EVENT_NAME, RETRO_HO_LB_APPEAR_ANIMATION_SHOWN)

    @property
    def hasTooltip(self):
        return False

    def onAppearAnimationPlayed(self):
        self.__lootBoxes.setSetting(RETRO_HO_LB_EVENT_NAME, RETRO_HO_LB_APPEAR_ANIMATION_SHOWN, True)

    def onClick(self):
        if self.__state not in _ACTIVE_STATES:
            return
        if not self.__lootBoxes.isAvailable(RETRO_HO_LB_EVENT_NAME):
            _logger.warning('Lootbox event %s is not available, banner click is ignored', RETRO_HO_LB_EVENT_NAME)
            return
        if self.__state == EventBannerState.INTRO:
            self.__lootBoxes.setSetting(RETRO_HO_LB_EVENT_NAME, RETRO_HO_LB_INTRO_SEEN, True)
            EventBannersContainer().onBannerUpdate(self)
        Views.load(ViewID.MAIN, eventName=RETRO_HO_LB_EVENT_NAME)

    def prepare(self):
        entry = self.__eventsService.getEntryData(self.NAME)
        if entry is None:
            self.__state, self.__timerValue = EventBannerState.INACTIVE, 0
            self.__startDate = self.__endDate = 0
        else:
            self.__startDate, self.__endDate = entry.startDate, entry.endDate
            isIntroSeen = bool(self.__lootBoxes.getSetting(RETRO_HO_LB_EVENT_NAME, RETRO_HO_LB_INTRO_SEEN))
            self.__state, self.__timerValue = self.__getBannerState(entry.endDate, getServerUTCTime(), isIntroSeen)
        self.startNotification()
        return

    def onDisappear(self):
        if not self._isVisible:
            return
        super(RetroHoLbEventBanner, self).onDisappear()
        self.stopNotification()

    def startPersistentListening(self):
        self.__lootBoxes.onStatusChanged += self.__onUpdate
        self.__lootBoxes.onBoxesAvailabilityChanged += self.__onUpdate

    def stopPersistentListening(self):
        self.__lootBoxes.onStatusChanged -= self.__onUpdate
        self.__lootBoxes.onBoxesAvailabilityChanged -= self.__onUpdate

    def __onUpdate(self, *_):
        if isRetroHoLbBannerAvailable():
            EventBannersContainer().onBannerUpdate(self)
        else:
            self.__eventsService.updateEntries()

    @staticmethod
    def __getBannerState(endDate, currentTime, isIntroSeen):
        state = EventBannerState.IN_PROGRESS if isIntroSeen else EventBannerState.INTRO
        return (state, max(endDate - currentTime, 0))

    def __isEndingSoon(self):
        return 0 < self.__timerValue <= _SHOW_TIMER_BEFORE_END

    def __getTimeToUpdate(self):
        timeLeft = max(self.__endDate - getServerUTCTime(), 0)
        if timeLeft > _SHOW_TIMER_BEFORE_END:
            return timeLeft - _SHOW_TIMER_BEFORE_END
        return timeLeft