from frameworks.wulf import ViewModel

class EventBannerModel(ViewModel):
    __slots__ = ()
    APPEAR_PENDING = 'pending'
    APPEAR_READY_TO_PLAY = 'readyToPlay'
    APPEAR_NONE = 'none'
    BG_SIZE_BIG = 'big'
    BG_SIZE_MEDIUM = 'medium'
    BG_SIZE_SMALL = 'small'

    def __init__(self, properties=18, commands=0):
        super(EventBannerModel, self).__init__(properties=properties, commands=commands)

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)

    def getBorderColor(self):
        return self._getString(1)

    def setBorderColor(self, value):
        self._setString(1, value)

    def getTitle(self):
        return self._getString(2)

    def setTitle(self, value):
        self._setString(2, value)

    def getIntroDescription(self):
        return self._getString(3)

    def setIntroDescription(self, value):
        self._setString(3, value)

    def getInProgressDescription(self):
        return self._getString(4)

    def setInProgressDescription(self, value):
        self._setString(4, value)

    def getTimerText(self):
        return self._getString(5)

    def setTimerText(self, value):
        self._setString(5, value)

    def getPluginPath(self):
        return self._getString(6)

    def setPluginPath(self, value):
        self._setString(6, value)

    def getBannerState(self):
        return self._getString(7)

    def setBannerState(self, value):
        self._setString(7, value)

    def getIconsPath(self):
        return self._getString(8)

    def setIconsPath(self, value):
        self._setString(8, value)

    def getVideosPath(self):
        return self._getString(9)

    def setVideosPath(self, value):
        self._setString(9, value)

    def getTimerValue(self):
        return self._getNumber(10)

    def setTimerValue(self, value):
        self._setNumber(10, value)

    def getEventStartDate(self):
        return self._getNumber(11)

    def setEventStartDate(self, value):
        self._setNumber(11, value)

    def getEventEndDate(self):
        return self._getNumber(12)

    def setEventEndDate(self, value):
        self._setNumber(12, value)

    def getAppearAnimationState(self):
        return self._getString(13)

    def setAppearAnimationState(self, value):
        self._setString(13, value)

    def getShowTimerBeforeEventEnd(self):
        return self._getNumber(14)

    def setShowTimerBeforeEventEnd(self, value):
        self._setNumber(14, value)

    def getIsMode(self):
        return self._getBool(15)

    def setIsMode(self, value):
        self._setBool(15, value)

    def getHasRewards(self):
        return self._getBool(16)

    def setHasRewards(self, value):
        self._setBool(16, value)

    def getIsVideoWithBlending(self):
        return self._getBool(17)

    def setIsVideoWithBlending(self, value):
        self._setBool(17, value)

    def _initialize(self):
        super(EventBannerModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addStringProperty('borderColor', '')
        self._addStringProperty('title', '')
        self._addStringProperty('introDescription', '')
        self._addStringProperty('inProgressDescription', '')
        self._addStringProperty('timerText', '')
        self._addStringProperty('pluginPath', '')
        self._addStringProperty('bannerState', '')
        self._addStringProperty('iconsPath', '')
        self._addStringProperty('videosPath', '')
        self._addNumberProperty('timerValue', 0)
        self._addNumberProperty('eventStartDate', 0)
        self._addNumberProperty('eventEndDate', 0)
        self._addStringProperty('appearAnimationState', '')
        self._addNumberProperty('showTimerBeforeEventEnd', 0)
        self._addBoolProperty('isMode', False)
        self._addBoolProperty('hasRewards', False)
        self._addBoolProperty('isVideoWithBlending', False)