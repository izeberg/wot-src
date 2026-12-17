from frameworks.wulf import ViewModel

class ChallengesAccessTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(ChallengesAccessTooltipModel, self).__init__(properties=properties, commands=commands)

    def getChallengeID(self):
        return self._getNumber(0)

    def setChallengeID(self, value):
        self._setNumber(0, value)

    def getChallengeName(self):
        return self._getString(1)

    def setChallengeName(self, value):
        self._setString(1, value)

    def getMissionsCount(self):
        return self._getNumber(2)

    def setMissionsCount(self, value):
        self._setNumber(2, value)

    def getShields(self):
        return self._getNumber(3)

    def setShields(self, value):
        self._setNumber(3, value)

    def _initialize(self):
        super(ChallengesAccessTooltipModel, self)._initialize()
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('challengeName', '')
        self._addNumberProperty('missionsCount', 0)
        self._addNumberProperty('shields', 0)