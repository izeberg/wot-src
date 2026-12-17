from comp7.gui.impl.gen.view_models.views.lobby.enums import Rank, SeasonName
from comp7.gui.impl.gen.view_models.views.lobby.base_event_state_model import BaseEventStateModel
from comp7.gui.impl.gen.view_models.views.lobby.division_info_model import DivisionInfoModel
from comp7.gui.impl.gen.view_models.views.lobby.qualification_model import QualificationModel

class EntryPointModel(BaseEventStateModel):
    __slots__ = ('onOpenMeta', 'onAnimationEnd', 'onEntryPointAnimationSeen')

    def __init__(self, properties=12, commands=3):
        super(EntryPointModel, self).__init__(properties=properties, commands=commands)

    @property
    def divisionInfo(self):
        return self._getViewModel(1)

    @staticmethod
    def getDivisionInfoType():
        return DivisionInfoModel

    @property
    def qualificationModel(self):
        return self._getViewModel(2)

    @staticmethod
    def getQualificationModelType():
        return QualificationModel

    def getSeasonName(self):
        return SeasonName(self._getString(3))

    def setSeasonName(self, value):
        self._setString(3, value.value)

    def getIsEnabled(self):
        return self._getBool(4)

    def setIsEnabled(self, value):
        self._setBool(4, value)

    def getRank(self):
        return Rank(self._getNumber(5))

    def setRank(self, value):
        self._setNumber(5, value.value)

    def getCurrentScore(self):
        return self._getNumber(6)

    def setCurrentScore(self, value):
        self._setNumber(6, value)

    def getPrevScore(self):
        return self._getNumber(7)

    def setPrevScore(self, value):
        self._setNumber(7, value)

    def getTopPercentage(self):
        return self._getNumber(8)

    def setTopPercentage(self, value):
        self._setNumber(8, value)

    def getRankInactivityCount(self):
        return self._getNumber(9)

    def setRankInactivityCount(self, value):
        self._setNumber(9, value)

    def getHasRankInactivity(self):
        return self._getBool(10)

    def setHasRankInactivity(self, value):
        self._setBool(10, value)

    def getIsEntryPointAnimationSeen(self):
        return self._getBool(11)

    def setIsEntryPointAnimationSeen(self, value):
        self._setBool(11, value)

    def _initialize(self):
        super(EntryPointModel, self)._initialize()
        self._addViewModelProperty('divisionInfo', DivisionInfoModel())
        self._addViewModelProperty('qualificationModel', QualificationModel())
        self._addStringProperty('seasonName')
        self._addBoolProperty('isEnabled', False)
        self._addNumberProperty('rank')
        self._addNumberProperty('currentScore', 0)
        self._addNumberProperty('prevScore', 0)
        self._addNumberProperty('topPercentage', 0)
        self._addNumberProperty('rankInactivityCount', -1)
        self._addBoolProperty('hasRankInactivity', False)
        self._addBoolProperty('isEntryPointAnimationSeen', False)
        self.onOpenMeta = self._addCommand('onOpenMeta')
        self.onAnimationEnd = self._addCommand('onAnimationEnd')
        self.onEntryPointAnimationSeen = self._addCommand('onEntryPointAnimationSeen')