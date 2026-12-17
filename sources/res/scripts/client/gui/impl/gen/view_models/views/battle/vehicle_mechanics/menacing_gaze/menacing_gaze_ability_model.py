from gui.impl.gen.view_models.views.battle.shared.ability_widget_state import State
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.battle.shared.hot_key_model import HotKeyModel
from gui.impl.gen.view_models.views.battle.shared.timer_model import TimerModel

class MenacingGazeAbilityModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(MenacingGazeAbilityModel, self).__init__(properties=properties, commands=commands)

    @property
    def cooldownTimer(self):
        return self._getViewModel(0)

    @staticmethod
    def getCooldownTimerType():
        return TimerModel

    def getHotKeys(self):
        return self._getArray(1)

    def setHotKeys(self, value):
        self._setArray(1, value)

    @staticmethod
    def getHotKeysType():
        return HotKeyModel

    def getHotKeyVisible(self):
        return self._getBool(2)

    def setHotKeyVisible(self, value):
        self._setBool(2, value)

    def getState(self):
        return State(self._getString(3))

    def setState(self, value):
        self._setString(3, value.value)

    def _initialize(self):
        super(MenacingGazeAbilityModel, self)._initialize()
        self._addViewModelProperty('cooldownTimer', TimerModel())
        self._addArrayProperty('hotKeys', Array())
        self._addBoolProperty('hotKeyVisible', False)
        self._addStringProperty('state', State.PRE_BATTLE.value)