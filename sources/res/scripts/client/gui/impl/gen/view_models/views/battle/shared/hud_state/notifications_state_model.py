from frameworks.wulf import ViewModel

class NotificationsStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(NotificationsStateModel, self).__init__(properties=properties, commands=commands)

    def getIsStatusTimerShown(self):
        return self._getBool(0)

    def setIsStatusTimerShown(self, value):
        self._setBool(0, value)

    def getIsButtonHintShown(self):
        return self._getBool(1)

    def setIsButtonHintShown(self, value):
        self._setBool(1, value)

    def getIsCalloutShown(self):
        return self._getBool(2)

    def setIsCalloutShown(self, value):
        self._setBool(2, value)

    def getIsOverlappedByHint(self):
        return self._getBool(3)

    def setIsOverlappedByHint(self, value):
        self._setBool(3, value)

    def _initialize(self):
        super(NotificationsStateModel, self)._initialize()
        self._addBoolProperty('isStatusTimerShown', False)
        self._addBoolProperty('isButtonHintShown', False)
        self._addBoolProperty('isCalloutShown', False)
        self._addBoolProperty('isOverlappedByHint', False)