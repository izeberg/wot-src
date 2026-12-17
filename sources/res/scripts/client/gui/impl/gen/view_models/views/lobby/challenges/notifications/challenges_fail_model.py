from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class ChallengesFailModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=3, commands=1):
        super(ChallengesFailModel, self).__init__(properties=properties, commands=commands)

    def getChallengeID(self):
        return self._getNumber(1)

    def setChallengeID(self, value):
        self._setNumber(1, value)

    def getChallengeName(self):
        return self._getString(2)

    def setChallengeName(self, value):
        self._setString(2, value)

    def _initialize(self):
        super(ChallengesFailModel, self)._initialize()
        self._addNumberProperty('challengeID', 0)
        self._addStringProperty('challengeName', '')
        self.onClick = self._addCommand('onClick')