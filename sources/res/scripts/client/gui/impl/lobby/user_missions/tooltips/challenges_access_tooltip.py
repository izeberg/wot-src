from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.user_missions.tooltips.challenges_access_tooltip_model import ChallengesAccessTooltipModel
from gui.impl.pub import ViewImpl
from helpers import dependency
from skeletons.gui.challenges import IChallengesController

class ChallengesAccessTooltip(ViewImpl):
    __challenges = dependency.descriptor(IChallengesController)

    def __init__(self, tokenID):
        settings = ViewSettings(R.views.mono.user_missions.tooltips.challenges_access_tooltip())
        settings.model = ChallengesAccessTooltipModel()
        super(ChallengesAccessTooltip, self).__init__(settings)
        self.__tokenID = tokenID

    @property
    def viewModel(self):
        return super(ChallengesAccessTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(ChallengesAccessTooltip, self)._onLoading(*args, **kwargs)
        with self.viewModel.transaction() as (model):
            challengeID = int(self.__tokenID.split(':')[(-1)])
            challenge = self.__challenges.getChallenge(challengeID)
            if challenge is not None:
                model.setChallengeID(challengeID)
                model.setChallengeName(challenge.name)
                model.setMissionsCount(len(challenge.questsIDs))
                model.setShields(challenge.attempts)
        return