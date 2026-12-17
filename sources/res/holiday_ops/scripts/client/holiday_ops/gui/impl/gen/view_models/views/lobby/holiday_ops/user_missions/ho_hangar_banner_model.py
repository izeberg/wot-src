from gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model import EventBannerModel

class HoHangarBannerModel(EventBannerModel):
    __slots__ = ('onClick', )
    PATH = 'coui://holiday_ops/gui/gameface/_dist/production/mono/plugins/holiday_ops/umg_banner/umg_banner.js'

    def __init__(self, properties=23, commands=1):
        super(HoHangarBannerModel, self).__init__(properties=properties, commands=commands)

    def getPosition(self):
        return self._getNumber(18)

    def setPosition(self, value):
        self._setNumber(18, value)

    def getLevel(self):
        return self._getNumber(19)

    def setLevel(self, value):
        self._setNumber(19, value)

    def getCurrentPoints(self):
        return self._getNumber(20)

    def setCurrentPoints(self, value):
        self._setNumber(20, value)

    def getMaxPoints(self):
        return self._getNumber(21)

    def setMaxPoints(self, value):
        self._setNumber(21, value)

    def getIsRomanNumbersAllowed(self):
        return self._getBool(22)

    def setIsRomanNumbersAllowed(self, value):
        self._setBool(22, value)

    def _initialize(self):
        super(HoHangarBannerModel, self)._initialize()
        self._addNumberProperty('position', 0)
        self._addNumberProperty('level', 1)
        self._addNumberProperty('currentPoints', 0)
        self._addNumberProperty('maxPoints', 1)
        self._addBoolProperty('isRomanNumbersAllowed', False)
        self.onClick = self._addCommand('onClick')