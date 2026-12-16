from __future__ import absolute_import
from typing import TYPE_CHECKING
from helpers import time_utils
if TYPE_CHECKING:
    from gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model import EventBannerModel

class BaseEventBanner(object):
    NAME = ''

    def __init__(self):
        super(BaseEventBanner, self).__init__()
        self._isVisible = False

    @property
    def isVisible(self):
        return self._isVisible

    @property
    def showTimerBeforeEventEnd(self):
        hoursBeforeEnd = 72
        return hoursBeforeEnd * time_utils.ONE_HOUR

    @property
    def playAppearAnim(self):
        return False

    @property
    def hasTooltip(self):
        return True

    def fillModel(self, model):
        model.setName(self.NAME)
        model.setShowTimerBeforeEventEnd(self.showTimerBeforeEventEnd)
        model.setHasTooltip(self.hasTooltip)

    def createToolTipContent(self, event):
        return

    def onClick(self):
        pass

    def onAppearAnimationPlayed(self):
        pass

    def prepare(self):
        pass

    def onAppear(self):
        self._isVisible = True

    def onDisappear(self):
        self._isVisible = False

    def startPersistentListening(self):
        pass

    def stopPersistentListening(self):
        pass