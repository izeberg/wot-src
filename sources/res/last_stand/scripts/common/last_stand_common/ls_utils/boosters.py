from __future__ import absolute_import
from builtins import round
from last_stand_common.last_stand_constants import BOOSTER_FACTOR_OPERATIONS
_UNBOOSTED_AFFECTED_COUNT = 1
_MIN_MUL_PERCENT = -1.0

def invalidFactorValue(operation, value):
    if operation == BOOSTER_FACTOR_OPERATIONS.MUL_PERCENT and value < _MIN_MUL_PERCENT:
        return ('mul_percent must be >= {0}, got {1}').format(_MIN_MUL_PERCENT, value)
    else:
        return


def getVehicleBoosterFactorsComponent(vehicle):
    return getattr(vehicle, 'lsBoosterFactors', None)


def affectedCountMultiplier(affectedCount):
    return float(max(affectedCount - _UNBOOSTED_AFFECTED_COUNT, 0))


def applyBoosterFactors(value, factors, factorNames, multiplier=1.0):
    if multiplier == 0.0:
        return value
    base = value
    chain = [ factors.get(factorName, {}) for factorName in factorNames ]
    for factorsByName in chain:
        value = _applyOperations(value, factorsByName, multiplier)

    return _clampToLimiters(value, base, chain)


def makeAbilityBooster(factors, factorNamesByParam, multiplier):
    return {'factors': factors, 'names': factorNamesByParam, 'multiplier': multiplier}


def applyAbilityBooster(value, abilityBooster, paramKind, useMultiplier=True):
    return int(round(applyAbilityBoosterFloat(value, abilityBooster, paramKind, useMultiplier)))


def applyAbilityBoosterFloat(value, abilityBooster, paramKind, useMultiplier=True):
    booster = abilityBooster or {}
    multiplier = booster.get('multiplier', 1.0) if useMultiplier else 1.0
    return applyBoosterFactors(value, booster.get('factors') or {}, (booster.get('names') or {}).get(paramKind, ()), multiplier)


def mergeModifier(current, value, operation):
    if operation in BOOSTER_FACTOR_OPERATIONS.LIMITERS:
        return _tightestLimiter(operation, current, value)
    else:
        if current is None:
            return value
        if operation == BOOSTER_FACTOR_OPERATIONS.MUL_PERCENT:
            return (1.0 + current) * (1.0 + value) - 1.0
        return current + value


def getFactorsDiff(factors1, factors2):
    factors1 = factors1 or {}
    factors2 = factors2 or {}
    factorsName = set()
    for fName in set(factors1.keys()) | set(factors2.keys()):
        entry1 = factors1.get(fName, {})
        entry2 = factors2.get(fName, {})
        if any(entry1.get(op) != entry2.get(op) for op in set(entry1.keys()) | set(entry2.keys())):
            factorsName.add(fName)

    return factorsName


def _applyOperations(value, factorsByName, multiplier):
    bonus = (value * factorsByName.get(BOOSTER_FACTOR_OPERATIONS.ADD_PERCENT, 0.0) + factorsByName.get(BOOSTER_FACTOR_OPERATIONS.ADD, 0.0)) * (1.0 + factorsByName.get(BOOSTER_FACTOR_OPERATIONS.MUL_PERCENT, 0.0))
    return value + bonus * multiplier


def _tightestLimiter(operation, current, value):
    if current is None:
        return value
    else:
        if operation == BOOSTER_FACTOR_OPERATIONS.MAX:
            return min(current, value)
        return max(current, value)


def _clampToLimiters(value, base, chain):
    for operation in (BOOSTER_FACTOR_OPERATIONS.MAX, BOOSTER_FACTOR_OPERATIONS.MIN):
        for factorsByName in chain:
            if operation in factorsByName:
                value = _tightestLimiter(operation, value, base * factorsByName[operation])

    return value