from enum import Enum
from frameworks.wulf import ViewModel

class FullStatsTab(Enum):
    NONE = 'none'
    STATS = 'stats'
    QUESTSPROGRESS = 'questsProgress'
    BOOSTERS = 'boosters'


class OverlaysStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(OverlaysStateModel, self).__init__(properties=properties, commands=commands)

    def getIsGuiVisible(self):
        return self._getBool(0)

    def setIsGuiVisible(self, value):
        self._setBool(0, value)

    def getFullStatsTab(self):
        return FullStatsTab(self._getString(1))

    def setFullStatsTab(self, value):
        self._setString(1, value.value)

    def getIsRadialMenuOpen(self):
        return self._getBool(2)

    def setIsRadialMenuOpen(self, value):
        self._setBool(2, value)

    def getIsExtendedInfoShown(self):
        return self._getBool(3)

    def setIsExtendedInfoShown(self, value):
        self._setBool(3, value)

    def getIsHelpOpen(self):
        return self._getBool(4)

    def setIsHelpOpen(self, value):
        self._setBool(4, value)

    def getIsCursorShown(self):
        return self._getBool(5)

    def setIsCursorShown(self, value):
        self._setBool(5, value)

    def getIsExternalUiSuspended(self):
        return self._getBool(6)

    def setIsExternalUiSuspended(self, value):
        self._setBool(6, value)

    def _initialize(self):
        super(OverlaysStateModel, self)._initialize()
        self._addBoolProperty('isGuiVisible', True)
        self._addStringProperty('fullStatsTab', FullStatsTab.NONE.value)
        self._addBoolProperty('isRadialMenuOpen', False)
        self._addBoolProperty('isExtendedInfoShown', False)
        self._addBoolProperty('isHelpOpen', False)
        self._addBoolProperty('isCursorShown', False)
        self._addBoolProperty('isExternalUiSuspended', False)