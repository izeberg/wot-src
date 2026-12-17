from enum import Enum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.battle.shared.timer_model import TimerModel
from gui.impl.gen.view_models.views.battle.vehicle_mechanics.menacing_gaze.menacing_gaze_buff_model import MenacingGazeBuffModel

class MarkState(Enum):
    NOT_MARKED = 'notMarked'
    INCREASE = 'increase'
    DECREASE_DELAY = 'decreaseDelay'
    DECREASE = 'decrease'
    FULL = 'full'


class MenacingGazeProgressModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(MenacingGazeProgressModel, self).__init__(properties=properties, commands=commands)

    @property
    def timer(self):
        return self._getViewModel(0)

    @staticmethod
    def getTimerType():
        return TimerModel

    def getState(self):
        return MarkState(self._getString(1))

    def setState(self, value):
        self._setString(1, value.value)

    def getStage(self):
        return self._getNumber(2)

    def setStage(self, value):
        self._setNumber(2, value)

    def getStagesTotal(self):
        return self._getNumber(3)

    def setStagesTotal(self, value):
        self._setNumber(3, value)

    def getTargetId(self):
        return self._getNumber(4)

    def setTargetId(self, value):
        self._setNumber(4, value)

    def getProgress(self):
        return self._getReal(5)

    def setProgress(self, value):
        self._setReal(5, value)

    def getBuffs(self):
        return self._getArray(6)

    def setBuffs(self, value):
        self._setArray(6, value)

    @staticmethod
    def getBuffsType():
        return MenacingGazeBuffModel

    def _initialize(self):
        super(MenacingGazeProgressModel, self)._initialize()
        self._addViewModelProperty('timer', TimerModel())
        self._addStringProperty('state', MarkState.NOT_MARKED.value)
        self._addNumberProperty('stage', 0)
        self._addNumberProperty('stagesTotal', 0)
        self._addNumberProperty('targetId', 0)
        self._addRealProperty('progress', 0.0)
        self._addArrayProperty('buffs', Array())