from __future__ import absolute_import
from gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model import ChallengesStartModel
from gui.impl.lobby.gf_notifications import NotificationBase
from gui.server_events.events_dispatcher import showChallenges

class ChallengesStartNotification(NotificationBase):

    def __init__(self, resId, *args, **kwargs):
        super(ChallengesStartNotification, self).__init__(resId, ChallengesStartModel(), *args, **kwargs)

    @property
    def viewModel(self):
        return self.getViewModel()

    def _getEvents(self):
        events = super(ChallengesStartNotification, self)._getEvents()
        return events + (
         (
          self.viewModel.onClick, self.__onClick),)

    def _update(self):
        data = self._getPayload()
        with self.viewModel as (tx):
            tx.setIsPopUp(self._isPopUp)
            tx.setFirst(data.get('first', False))
            tx.setChallengeID(data.get('challengeID', 0))
            tx.setChallengeName(data.get('challengeName', ''))
            tx.setIsSpecial(data.get('isSpecial', False))

    def __onClick(self):
        data = self._getPayload()
        showChallenges(data.get('challengeID') if data.get('isSpecial') else None)
        self._closeNotificationCenter()
        return