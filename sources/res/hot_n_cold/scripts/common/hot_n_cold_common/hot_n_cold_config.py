from __future__ import absolute_import, division
import math, typing
from collections import Counter
from arena_bonus_type_caps import ARENA_BONUS_TYPE_CAPS
from dict2model import exceptions, fields, models, schemas, validate
from game_params_common.schema import GameParamsSchema
from items.attributes_helpers import DYNAMIC_ATTR_PREFIX, MODIFIER_FILTER_TYPE, MODIFIER_TYPE, readModifiers
from hot_n_cold_constants import COLD_LEVEL, HOT_N_COLD_CONFIG_FILE_NAME, HOT_N_COLD_GAME_PARAMS_KEY
if typing.TYPE_CHECKING:
    from Arena import Arena
    from ResMgr import DataSection
    from game_params_common.scope import CellArenaScopeContext
    TModifier = typing.Tuple[(str, str, str, float, str)]

class StateModel(models.Model):
    __slots__ = ('duration', 'damageStealFactor', 'modifiers')

    def __init__(self, duration, damageStealFactor, modifiers):
        super(StateModel, self).__init__()
        self.duration = duration
        self.damageStealFactor = damageStealFactor
        self.modifiers = modifiers


class LifestealModel(models.Model):
    __slots__ = ('startHealthFraction', 'maxMultiplier', 'criticalHealthFraction',
                 'criticalMultiplier')

    def __init__(self, startHealthFraction, maxMultiplier, criticalHealthFraction, criticalMultiplier):
        super(LifestealModel, self).__init__()
        self.startHealthFraction = startHealthFraction
        self.maxMultiplier = maxMultiplier
        self.criticalHealthFraction = criticalHealthFraction
        self.criticalMultiplier = criticalMultiplier


class HeatLockModel(models.Model):
    __slots__ = ('threshold', )

    def __init__(self, threshold):
        super(HeatLockModel, self).__init__()
        self.threshold = threshold


class StatesModel(models.Model):
    __slots__ = ('state', )

    def __init__(self, state):
        super(StatesModel, self).__init__()
        self.state = state


class HotNColdConfigModel(models.Model):
    __slots__ = ('states', 'lifesteal', 'heatLock')

    def __init__(self, states, lifesteal, heatLock):
        super(HotNColdConfigModel, self).__init__()
        self.states = states
        self.lifesteal = lifesteal
        self.heatLock = heatLock


def _readStateModifiers(section):
    return readModifiers((None, HOT_N_COLD_CONFIG_FILE_NAME), section)


def getModifierName(modifier):
    _, _, attrName, _, _ = modifier
    return attrName


_stateSchema = schemas.Schema(fields={'duration': fields.Float(required=False, default=0.0), 
   'damageStealFactor': fields.Float(required=False, default=0.0), 
   'modifiers': fields.Field(required=False, default=list)}, modelClass=StateModel, checkUnknown=True)
_statesSchema = schemas.Schema(fields={'state': fields.UniCapList(_stateSchema, required=True, deserializedValidators=validate.Length(minValue=1))}, modelClass=StatesModel, checkUnknown=True)
_lifestealSchema = schemas.Schema(fields={name:fields.Float(required=True) for name in LifestealModel.__slots__}, modelClass=LifestealModel, checkUnknown=True)
_heatLockSchema = schemas.Schema(fields={'threshold': fields.Integer(required=True)}, modelClass=HeatLockModel, checkUnknown=True)

def _validateConfig(config):
    problems = []
    for level, state in enumerate(config.states.state):
        if not _isFinite(state.duration):
            problems.append(('state {}: duration must be a finite number, got {}').format(level, state.duration))
        else:
            if level == COLD_LEVEL:
                if state.duration != 0:
                    problems.append(('state {} (Cold) never expires, duration must be 0, got {}').format(level, state.duration))
            else:
                if state.duration <= 0:
                    problems.append(('state {}: duration must be above 0, got {}; is <duration> missing?').format(level, state.duration))
                if not _isFinite(state.damageStealFactor):
                    problems.append(('state {}: damageStealFactor must be a finite number, got {}').format(level, state.damageStealFactor))
                elif state.damageStealFactor < 0:
                    problems.append(('state {}: damageStealFactor must not be negative, got {}').format(level, state.damageStealFactor))
                nameCounts = Counter(getModifierName(modifier) for modifier in state.modifiers)
                for name in sorted(name for name, count in nameCounts.items() if count > 1):
                    problems.append(('state {}: modifier {} is listed more than once').format(level, name))

            for opType, attrType, attrName, value, filterName in state.modifiers:
                if attrType != DYNAMIC_ATTR_PREFIX:
                    problems.append(('state {}: modifier {}{} is not a {} attribute').format(level, attrType, attrName, DYNAMIC_ATTR_PREFIX))
                if not _isFinite(value):
                    problems.append(('state {}: modifier {} has value {}; it must be a finite number').format(level, attrName, value))
                elif opType == MODIFIER_TYPE.MUL and value <= 0:
                    problems.append(('state {}: modifier {} multiplies by {}; a multiplier must be above 0').format(level, attrName, value))
                if filterName != MODIFIER_FILTER_TYPE.COMMON:
                    problems.append(('state {}: modifier {} has filter {}; only {} is applied').format(level, attrName, filterName, MODIFIER_FILTER_TYPE.COMMON))

    problems.extend(_lifestealProblems(config.lifesteal))
    if config.heatLock is not None and config.heatLock.threshold < 1:
        problems.append(('heatLock: threshold is the living vehicles of a team, it must be at least 1, got {}').format(config.heatLock.threshold))
    if problems:
        raise exceptions.ValidationError(exceptions.ValidationErrorMessage(problems, title=HOT_N_COLD_GAME_PARAMS_KEY))
    return


def _lifestealProblems(scaling):
    problems = []
    for name in LifestealModel.__slots__:
        value = getattr(scaling, name)
        if not _isFinite(value):
            problems.append(('lifesteal: {} must be a finite number, got {}').format(name, value))

    if problems:
        return problems
    if not 0 < scaling.startHealthFraction <= 1:
        problems.append(('lifesteal: startHealthFraction is a share of max HP, it must be within (0, 1], got {}').format(scaling.startHealthFraction))
    if scaling.maxMultiplier < 1:
        problems.append(('lifesteal: maxMultiplier makes lifesteal grow as HP drops, it must be at least 1, got {}').format(scaling.maxMultiplier))
    if not 0 <= scaling.criticalHealthFraction <= 1:
        problems.append(('lifesteal: criticalHealthFraction is a share of max HP, it must be within [0, 1], got {}').format(scaling.criticalHealthFraction))
    if scaling.criticalMultiplier < 1:
        problems.append(('lifesteal: criticalMultiplier is a boost, it must be at least 1, got {}').format(scaling.criticalMultiplier))
    return problems


def _isFinite(value):
    return not (math.isnan(value) or math.isinf(value))


hotNColdConfigSchema = GameParamsSchema[HotNColdConfigModel](gameParamsKey=HOT_N_COLD_GAME_PARAMS_KEY, fields={'states': fields.Nested(_statesSchema, required=True), 
   'lifesteal': fields.Nested(_lifestealSchema, required=True), 
   'heatLock': fields.Nested(_heatLockSchema, required=False, default=None)}, modelClass=HotNColdConfigModel, checkUnknown=True, deserializedValidators=_validateConfig, usedInReplay=True, readers={'modifiers': _readStateModifiers})

def cellArenaScopePreprocessor(config, context):
    isHotNColdArena = ARENA_BONUS_TYPE_CAPS.checkAny(context.bonusType, ARENA_BONUS_TYPE_CAPS.HOT_N_COLD, specificOverrides=context.bonusCapsOverrides)
    if isHotNColdArena:
        return config
    else:
        return


def getArenaConfig(arena):
    if arena is None:
        return
    else:
        return hotNColdConfigSchema.getModel(arena=arena)


def getStatesCount(config):
    return len(config.states.state)


def getHotLevelsCount(config):
    return getStatesCount(config) - 1


def getHotDuration(config, level):
    state = _findState(config, level)
    if state is not None:
        return state.duration
    else:
        return 0.0


def getDamageStealFactor(config, level):
    state = _findState(config, level)
    if state is not None:
        return state.damageStealFactor
    else:
        return 0.0


def getLifestealBasePercents(config):
    if config is None:
        return {}
    else:
        return {level:state.damageStealFactor * 100 for level, state in enumerate(config.states.state) if state.damageStealFactor > 0 if state.damageStealFactor > 0}


def getLifestealHpMultiplier(config, healthFraction):
    if config is None:
        return 1.0
    else:
        scaling = config.lifesteal
        healthFraction = min(max(healthFraction, 0.0), 1.0)
        multiplier = 1.0
        if healthFraction < scaling.startHealthFraction:
            missingFraction = (scaling.startHealthFraction - healthFraction) / scaling.startHealthFraction
            multiplier += (scaling.maxMultiplier - 1.0) * missingFraction
        if isCriticalHealth(config, healthFraction):
            multiplier *= scaling.criticalMultiplier
        return multiplier


def isCriticalHealth(config, healthFraction):
    if config is None:
        return False
    else:
        return healthFraction <= config.lifesteal.criticalHealthFraction


def getHeatLockThreshold(config):
    if config is None or config.heatLock is None:
        return
    return config.heatLock.threshold


def getStateDuration(config, level, canExpire):
    if canExpire:
        return getHotDuration(config, level)
    return 0.0


def getModifiers(config, level):
    state = _findState(config, level)
    if state is not None:
        return state.modifiers
    else:
        return []


def _findState(config, level):
    if config is None or not 0 <= level < getStatesCount(config):
        return
    return config.states.state[level]