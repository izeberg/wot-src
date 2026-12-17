from frameworks.wulf import Array, ViewModel
from hot_n_cold.gui.impl.gen.view_models.views.lobby.tooltips.hot_n_cold_modifier_value_model import HotNColdModifierValueModel

class HotNColdModifierRowModel(ViewModel):
    __slots__ = ()
    TURRET_TRAVERSE = 'turretTraverse'
    TOP_SPEED = 'topSpeed'
    GUN_LOADING = 'gunLoading'
    TRAVERSE = 'traverse'
    SHELL_DAMAGE = 'shellDamage'
    ENGINE_POWER = 'enginePower'
    DISPERSION = 'dispersion'
    SHELL_VELOCITY = 'shellVelocity'
    RAMMING_DAMAGE = 'rammingDamage'
    SHELL_PENETRATION = 'shellPenetration'
    LIFE_STEAL = 'lifeSteal'

    def __init__(self, properties=2, commands=0):
        super(HotNColdModifierRowModel, self).__init__(properties=properties, commands=commands)

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)

    def getValues(self):
        return self._getArray(1)

    def setValues(self, value):
        self._setArray(1, value)

    @staticmethod
    def getValuesType():
        return HotNColdModifierValueModel

    def _initialize(self):
        super(HotNColdModifierRowModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addArrayProperty('values', Array())