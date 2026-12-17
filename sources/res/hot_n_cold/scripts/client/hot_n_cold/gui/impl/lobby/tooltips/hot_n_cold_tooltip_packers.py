from __future__ import absolute_import
import logging, typing
from items.attributes_helpers import MODIFIER_TYPE
from hot_n_cold.gui.impl.gen.view_models.views.lobby.tooltips.hot_n_cold_modifier_row_model import HotNColdModifierRowModel
from hot_n_cold.gui.impl.gen.view_models.views.lobby.tooltips.hot_n_cold_modifier_value_model import HotNColdModifierValueModel, ValueType
from hot_n_cold_common.hot_n_cold_config import getDamageStealFactor, getHotLevelsCount, getModifiers
from hot_n_cold_constants import COLD_LEVEL, ClientDomain
if typing.TYPE_CHECKING:
    from typing import List, Optional, Tuple
    from frameworks.wulf import Array
    from hot_n_cold.gui.fun_random.sub_modes.hot_n_cold_modifiers_data_provider import HotNColdModifiersDataProvider
    from hot_n_cold_common.hot_n_cold_config import HotNColdConfigModel
    TValue = Tuple[(ValueType, float)]
_logger = logging.getLogger(__name__)
_VALUE_TYPE_BY_OP = {MODIFIER_TYPE.MUL: ValueType.MUL, 
   MODIFIER_TYPE.ADD: ValueType.ADD}

class _RowSpec(object):
    __slots__ = ('name', 'attrNames', 'higherIsBetter')

    def __init__(self, name, attrNames=(), higherIsBetter=True):
        self.name = name
        self.attrNames = attrNames
        self.higherIsBetter = higherIsBetter

    def getValue(self, config, level):
        raise NotImplementedError

    def isBuff(self, value):
        valueType, rawValue = value
        change = rawValue - 1.0 if valueType == ValueType.MUL else rawValue
        if self.higherIsBetter:
            return change >= 0
        return change <= 0


class _ModifierRowSpec(_RowSpec):
    __slots__ = ('allowsAdd', )

    def __init__(self, name, attrNames, higherIsBetter=True, allowsAdd=False):
        super(_ModifierRowSpec, self).__init__(name, attrNames, higherIsBetter)
        self.allowsAdd = allowsAdd

    def getValue(self, config, level):
        values = []
        for opType, _, attrName, rawValue, _ in getModifiers(config, level):
            if attrName not in self.attrNames:
                continue
            if opType == MODIFIER_TYPE.MUL or opType == MODIFIER_TYPE.ADD and self.allowsAdd:
                values.append((_VALUE_TYPE_BY_OP[opType], rawValue))
            else:
                _logger.error('Tooltip row %s: modifier %s %s does not fit the row label, the row skips it', self.name, opType, attrName)

        if not values:
            return None
        else:
            if len(set(values)) > 1:
                _logger.error('Tooltip row %s, state %s: %s have different values %s, showing the first one', self.name, level, self.attrNames, values)
            return values[0]


class _LifeStealRowSpec(_RowSpec):
    __slots__ = ()

    def getValue(self, config, level):
        factor = getDamageStealFactor(config, level)
        if factor:
            return (ValueType.SHARE, factor)
        else:
            return


_ROWS = (
 _ModifierRowSpec(HotNColdModifierRowModel.TURRET_TRAVERSE, ('turret/rotationSpeed', )),
 _ModifierRowSpec(HotNColdModifierRowModel.TOP_SPEED, ('vehicle/fwMaxSpeedBonus', 'vehicle/bkMaxSpeedBonus'), allowsAdd=True),
 _ModifierRowSpec(HotNColdModifierRowModel.GUN_LOADING, ('gun/reloadTime', ), higherIsBetter=False),
 _ModifierRowSpec(HotNColdModifierRowModel.TRAVERSE, ('vehicle/rotationSpeed', )),
 _ModifierRowSpec(HotNColdModifierRowModel.SHELL_DAMAGE, ('damageFactor', )),
 _ModifierRowSpec(HotNColdModifierRowModel.ENGINE_POWER, ('engine/power', )),
 _ModifierRowSpec(HotNColdModifierRowModel.DISPERSION, ('chassis/shotDispersionFactors/movement',
                                                       'chassis/shotDispersionFactors/rotation',
                                                       'gun/shotDispersionFactors/turretRotation'), higherIsBetter=False),
 _ModifierRowSpec(HotNColdModifierRowModel.SHELL_VELOCITY, ('gun/shots/speed', )),
 _ModifierRowSpec(HotNColdModifierRowModel.RAMMING_DAMAGE, ('ramming', )),
 _ModifierRowSpec(HotNColdModifierRowModel.SHELL_PENETRATION, ('gun/piercing', )),
 _LifeStealRowSpec(HotNColdModifierRowModel.LIFE_STEAL))
_SHOWN_ATTR_NAMES = frozenset(attrName for spec in _ROWS for attrName in spec.attrNames)

def packModifierRows(modifiersDomain, provider, rows):
    rows.clear()
    config = provider.getConfig()
    if modifiersDomain == ClientDomain.HOT_N_COLD_COLD:
        _packConfigRows(config, (COLD_LEVEL,), rows)
    elif modifiersDomain == ClientDomain.HOT_N_COLD_HOT:
        hotLevels = tuple(range(COLD_LEVEL + 1, getHotLevelsCount(config) + 1)) if config is not None else ()
        _packConfigRows(config, hotLevels, rows)
    else:
        _logger.error("Unknown Hot'n'Cold modifiers domain %s", modifiersDomain)
    rows.invalidate()
    return


def _packConfigRows(config, levels, rows):
    for level in levels:
        for _, _, attrName, _, _ in getModifiers(config, level):
            if attrName not in _SHOWN_ATTR_NAMES:
                _logger.error('Tooltip: modifier %s of state %s has no tooltip row, it is not shown', attrName, level)

    for spec in _ROWS:
        values = [ spec.getValue(config, level) for level in levels ]
        if all(value is None for value in values):
            continue
        rows.addViewModel(_makeRow(spec, values))


def _makeRow(spec, values):
    row = HotNColdModifierRowModel()
    row.setName(spec.name)
    valuesArray = row.getValues()
    for value in values:
        valueType, rawValue = value if value is not None else (ValueType.NONE, 0.0)
        valueModel = HotNColdModifierValueModel()
        valueModel.setValueType(valueType)
        valueModel.setValue(rawValue)
        if value is not None:
            valueModel.setIsBuff(spec.isBuff(value))
        valuesArray.addViewModel(valueModel)

    valuesArray.invalidate()
    return row