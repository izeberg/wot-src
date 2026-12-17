from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class ChallengesShieldUsedModel(NotificationBaseModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=4, commands=1):
        super(ChallengesShieldUsedModel, self).__init__(properties=properties, commands=commands)

    def getChallengeID(self):
        return self._getNumber(1)

    def setChallengeID(self, value):
        self._setNumber(1, value)

    def getAttempts(self):
        return self._getNumber(2)

    def setAttempts(self, value):
        self._setNumber(2, value)

    def getMissionID(self):
        return self._getString(3)

    def setMissionID(self, value):
        self._setString(3, value)

    def _initialize(self):
        super(ChallengesShieldUsedModel, self)._initialize()
        self._addNumberProperty('challengeID', 0)
        self._addNumberProperty('attempts', 0)
        self._addStringProperty('missionID', '')
        self.onClick = self._addCommand('onClick')