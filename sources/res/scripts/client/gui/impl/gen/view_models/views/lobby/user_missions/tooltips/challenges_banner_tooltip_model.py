from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.common.missions.challenge_mission_model import ChallengeMissionModel

class ChallengesBannerTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(ChallengesBannerTooltipModel, self).__init__(properties=properties, commands=commands)

    @property
    def mission(self):
        return self._getViewModel(0)

    @staticmethod
    def getMissionType():
        return ChallengeMissionModel

    def getChallengeID(self):
        return self._getNumber(1)

    def setChallengeID(self, value):
        self._setNumber(1, value)

    def getIsActive(self):
        return self._getBool(2)

    def setIsActive(self, value):
        self._setBool(2, value)

    def getTime(self):
        return self._getNumber(3)

    def setTime(self, value):
        self._setNumber(3, value)

    def getChallengeName(self):
        return self._getString(4)

    def setChallengeName(self, value):
        self._setString(4, value)

    def getCompletedMissions(self):
        return self._getNumber(5)

    def setCompletedMissions(self, value):
        self._setNumber(5, value)

    def getTotalMissions(self):
        return self._getNumber(6)

    def setTotalMissions(self, value):
        self._setNumber(6, value)

    def getRemainingAttempts(self):
        return self._getNumber(7)

    def setRemainingAttempts(self, value):
        self._setNumber(7, value)

    def _initialize(self):
        super(ChallengesBannerTooltipModel, self)._initialize()
        self._addViewModelProperty('mission', ChallengeMissionModel())
        self._addNumberProperty('challengeID', 0)
        self._addBoolProperty('isActive', False)
        self._addNumberProperty('time', 0)
        self._addStringProperty('challengeName', '')
        self._addNumberProperty('completedMissions', 0)
        self._addNumberProperty('totalMissions', 0)
        self._addNumberProperty('remainingAttempts', 0)