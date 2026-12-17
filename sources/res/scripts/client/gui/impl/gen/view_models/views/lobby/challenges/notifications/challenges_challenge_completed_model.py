from frameworks.wulf import Array
from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel
from gui.impl.gen.view_models.views.lobby.challenges.bonus_model import BonusModel

class ChallengesChallengeCompletedModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=5, commands=1):
        super(ChallengesChallengeCompletedModel, self).__init__(properties=properties, commands=commands)

    def getChallengeID(self):
        return self._getNumber(1)

    def setChallengeID(self, value):
        self._setNumber(1, value)

    def getChallengeName(self):
        return self._getString(2)

    def setChallengeName(self, value):
        self._setString(2, value)

    def getAnyMissionsLeft(self):
        return self._getBool(3)

    def setAnyMissionsLeft(self, value):
        self._setBool(3, value)

    def getRewards(self):
        return self._getArray(4)

    def setRewards(self, value):
        self._setArray(4, value)

    @staticmethod
    def getRewardsType():
        return BonusModel

    def _initialize(self):
        super(ChallengesChallengeCompletedModel, self)._initialize()
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('challengeName', '')
        self._addBoolProperty('anyMissionsLeft', False)
        self._addArrayProperty('rewards', Array())
        self.onClick = self._addCommand('onClick')