from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.user_missions.tooltips.challenges_shields_tooltip_model import ChallengesShieldsTooltipModel
from gui.impl.pub import ViewImpl

class ChallengesShieldsTooltip(ViewImpl):

    def __init__(self, challengeID):
        settings = ViewSettings(R.views.mono.user_missions.tooltips.challenges_shields_tooltip())
        settings.model = ChallengesShieldsTooltipModel()
        super(ChallengesShieldsTooltip, self).__init__(settings)
        self.__challengeID = challengeID

    @property
    def viewModel(self):
        return super(ChallengesShieldsTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(ChallengesShieldsTooltip, self)._onLoading(*args, **kwargs)
        self.viewModel.setChallengeID(self.__challengeID)