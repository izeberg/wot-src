from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.challenges.bonus_model import BonusModel

class AwardsViewModel(ViewModel):
    __slots__ = ('onClose', 'onHangar', 'onChallenges')

    def __init__(self, properties=6, commands=3):
        super(AwardsViewModel, self).__init__(properties=properties, commands=commands)

    def getChallengeID(self):
        return self._getNumber(0)

    def setChallengeID(self, value):
        self._setNumber(0, value)

    def getChallengeName(self):
        return self._getString(1)

    def setChallengeName(self, value):
        self._setString(1, value)

    def getIsCompleted(self):
        return self._getBool(2)

    def setIsCompleted(self, value):
        self._setBool(2, value)

    def getIsAvailable(self):
        return self._getBool(3)

    def setIsAvailable(self, value):
        self._setBool(3, value)

    def getRewards(self):
        return self._getArray(4)

    def setRewards(self, value):
        self._setArray(4, value)

    @staticmethod
    def getRewardsType():
        return BonusModel

    def getMainReward(self):
        return self._getArray(5)

    def setMainReward(self, value):
        self._setArray(5, value)

    @staticmethod
    def getMainRewardType():
        return BonusModel

    def _initialize(self):
        super(AwardsViewModel, self)._initialize()
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('challengeName', '')
        self._addBoolProperty('isCompleted', False)
        self._addBoolProperty('isAvailable', False)
        self._addArrayProperty('rewards', Array())
        self._addArrayProperty('mainReward', Array())
        self.onClose = self._addCommand('onClose')
        self.onHangar = self._addCommand('onHangar')
        self.onChallenges = self._addCommand('onChallenges')