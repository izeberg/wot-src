from frameworks.wulf import Array
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel
from gui.impl.gen.view_models.views.lobby.challenges.bonus_model import BonusModel

class ChallengesMissionCompletedModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=4, commands=1):
        super(ChallengesMissionCompletedModel, self).__init__(properties=properties, commands=commands)

    def getChallengeID(self):
        return self._getNumber(1)

    def setChallengeID(self, value):
        self._setNumber(1, value)

    def getMissionID(self):
        return self._getString(2)

    def setMissionID(self, value):
        self._setString(2, value)

    def getRewards(self):
        return self._getArray(3)

    def setRewards(self, value):
        self._setArray(3, value)

    @staticmethod
    def getRewardsType():
        return BonusModel

    def _initialize(self):
        super(ChallengesMissionCompletedModel, self)._initialize()
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('missionID', '')
        self._addArrayProperty('rewards', Array())
        self.onClick = self._addCommand('onClick')