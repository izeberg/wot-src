from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class ChallengesStartModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=5, commands=1):
        super(ChallengesStartModel, self).__init__(properties=properties, commands=commands)

    def getFirst(self):
        return self._getBool(1)

    def setFirst(self, value):
        self._setBool(1, value)

    def getChallengeID(self):
        return self._getNumber(2)

    def setChallengeID(self, value):
        self._setNumber(2, value)

    def getChallengeName(self):
        return self._getString(3)

    def setChallengeName(self, value):
        self._setString(3, value)

    def getIsSpecial(self):
        return self._getBool(4)

    def setIsSpecial(self, value):
        self._setBool(4, value)

    def _initialize(self):
        super(ChallengesStartModel, self)._initialize()
        self._addBoolProperty('first', False)
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('challengeName', '')
        self._addBoolProperty('isSpecial', False)
        self.onClick = self._addCommand('onClick')