from gui.impl.gen.view_models.common.notification_base_model import NotificationBaseModel

class ManualClaimModel(NotificationBaseModel):
    __slots__ = ('onClick', 'onClose')

    def __init__(self, properties=2, commands=2):
        super(ManualClaimModel, self).__init__(properties=properties, commands=commands)

    def getIsDisabled(self):
        return self._getBool(1)

    def setIsDisabled(self, value):
        self._setBool(1, value)

    def _initialize(self):
        super(ManualClaimModel, self)._initialize()
        self._addBoolProperty('isDisabled', False)
        self.onClick = self._addCommand('onClick')
        self.onClose = self._addCommand('onClose')