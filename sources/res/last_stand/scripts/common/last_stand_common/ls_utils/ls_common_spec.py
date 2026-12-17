from __future__ import absolute_import
from soft_exception import SoftException
from xml_config_specs import ObjParam, ListParam, StrParam, FloatParam, BoolParam, IntParam, DictParam, SimpleParam
from last_stand_common.last_stand_constants import ABILITY_BOOSTER_PARAM, BOOSTER_FACTOR_NAMES, BOOSTER_FACTOR_OPERATIONS, SELF_APPLIED_FACTORS_BY_PARAM
RESERVED_GROUP_PARAM_NAMES = frozenset(('duration', 'uniqueGroup'))

class AbilityBoosterFactorsParam(SimpleParam):
    _DEFAULT = {}

    def _read(self, section, name):
        subsection = section[name]
        if subsection is None:
            return {}
        else:
            result = {}
            for kind, paramSection in subsection.items():
                if kind not in ABILITY_BOOSTER_PARAM.ALL:
                    raise SoftException(('LS ability booster factors: param kind "{0}" not valid, check ABILITY_BOOSTER_PARAM').format(kind))
                selfApplied = SELF_APPLIED_FACTORS_BY_PARAM.get(kind, ())
                factorNames = paramSection.asString.split()
                for factorName in factorNames:
                    if factorName not in BOOSTER_FACTOR_NAMES.ALL:
                        raise SoftException(('LS ability booster factors: "{0}" factor "{1}" not valid, check BOOSTER_FACTOR_NAMES').format(kind, factorName))
                    if factorName in selfApplied:
                        raise SoftException(('LS ability booster factors: "{0}" must not list "{1}" - the side that receives the effect already applies that factor itself, so listing it here grants it twice. See SELF_APPLIED_FACTORS_BY_PARAM').format(kind, factorName))

                result[kind] = factorNames

            return result


class AbilityBoosterKindParam(StrParam):

    def _read(self, section, name):
        kind = super(AbilityBoosterKindParam, self)._read(section, name)
        if kind and kind not in ABILITY_BOOSTER_PARAM.ALL:
            raise SoftException(('LS ability booster param: kind "{0}" not valid, check ABILITY_BOOSTER_PARAM').format(kind))
        return kind


class DeviceListParam(StrParam):
    _ALL_DEVICES = ('all', 'true')

    def _read(self, section, name):
        value = super(DeviceListParam, self)._read(section, name)
        items = value.lower().split()
        if set(self._ALL_DEVICES).intersection(items):
            return True
        return items


def makeNotificationSpecs():
    return dict(buffKey=StrParam(), params=ListParam(valueParam=ObjParam(key=StrParam(), value=FloatParam(), abilityBoosterParam=AbilityBoosterKindParam())))


def makeBoosterFactorsSpec():
    return DictParam(valueParam=ObjParam(**{operation:FloatParam(default=0.0) for operation in BOOSTER_FACTOR_OPERATIONS.ALL}))


def makeRadiusAoESpec():
    return dict(radius=FloatParam(default=0.0), team=IntParam(default=1), maxVehicles=IntParam(default=10), buffName=StrParam(default=''), groupDuration=FloatParam(default=0.0), groupUnique=BoolParam(default=True), includeSelf=BoolParam(default=False))


def makeBuffRepairSpec():
    return dict(healAmount=IntParam(default=0), healFactor=FloatParam(default=0.0), stopFire=BoolParam(default=False), reloadGun=BoolParam(default=False), healCrew=BoolParam(default=False), healDevices=DeviceListParam(), replenishShells=BoolParam(default=False), replenishEquipments=BoolParam(default=False), replenishRocketAccelerator=BoolParam(default=False), replenishOptDevs=BoolParam(default=False), removeStun=BoolParam(default=False), repairReason=StrParam(default='BASIC_REPAIR'))