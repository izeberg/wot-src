from __future__ import absolute_import
from functools import partial
from cache import cached_property
from constants import IS_CELLAPP, IS_DEVELOPMENT
from extension_utils import importClass, ResMgr
from py2to3.backport.inspect import getargspec
from soft_exception import SoftException
from xml_config_specs import ObjParam
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, List, Tuple
    from ResMgr import DataSection

def groupComponent(**specs):

    def decorator(componentCls):

        def config(self):
            parts = self.keyName.split('__')
            if len(parts) == 2 or len(parts) == 3:
                groupName = parts[0]
                idx = parts[(-1)]
                return DynComponentsGroupsRepo.getGroup(groupName)[int(idx)][1].config
            else:
                return

        allSpecs = {}
        for base in componentCls.__bases__:
            baseReader = getattr(base, 'groupComponentReader', None)
            if isinstance(baseReader, ObjParam):
                allSpecs.update(baseReader._specs)

        allSpecs.update(specs)
        componentCls.groupComponentReader = ObjParam(**allSpecs)
        componentCls.groupComponentConfig = cached_property(config)
        return componentCls

    return decorator


class _UnregisteredComponentConfig(object):
    pass


class _GroupComponentEntry(object):

    def __init__(self, config, createInitParams):
        self._config = config
        self._createInitParams = createInitParams

    @property
    def config(self):
        return self._config

    def makeInitParams(self, kwargs):
        return self._createInitParams(self._config, kwargs)


class DynComponentsGroupsRepo(object):
    _CONFIG = 'scripts/item_defs/dyn_components_groups.xml'
    _DOMAIN = 'server' if IS_CELLAPP else 'client'
    _RELOAD = IS_DEVELOPMENT
    _reader = None

    @classmethod
    def init(cls):
        cls._reader = DynComponentsGroupsReader(cls._CONFIG, cls._DOMAIN, hotReload=cls._RELOAD)

    @classmethod
    def getGroup(cls, groupName):
        return cls._reader.getGroup(groupName)


class DynComponentsGroupsReader(object):

    def __init__(self, configPath, domain='', hotReload=False):
        self._configPath = configPath
        self._domain = domain
        self._hotReload = hotReload
        section = ResMgr.openSection(configPath)
        self._groups = self._readGroups(section)

    def getGroup(self, groupName):
        if self._hotReload:
            groupSection = ResMgr.openSection(self._configPath)[groupName]
            if groupSection:
                self._groups[groupName] = self._readGroup(groupSection)
        if groupName not in self._groups:
            raise SoftException('No dynamic components group "(%s)" found!' % groupName)
        return self._groups.get(groupName, [])

    def _readGroups(self, section):
        groups = {}
        for groupName, groupSection in section.items():
            if groupName.startswith('xmlns:'):
                continue
            if groupName in groups:
                raise SoftException('Duplicated dynamic components group "(%s)" in xml config!' % groupName)
            groups[groupName] = self._readGroup(groupSection)

        return groups

    def _readGroup(self, section):
        group = []
        for componentType, componentSection in section.items():
            componentClass = importClass(componentType, componentType)
            componentReader = getattr(componentClass, 'groupComponentReader', None)
            config = componentReader.read(componentSection, self._domain) if componentReader else _UnregisteredComponentConfig()
            group.append((componentType,
             _GroupComponentEntry(config, partial(self._createInitParams, componentClass))))

        return group

    @classmethod
    def _createInitParams(cls, compCls, cfg, kwargs):
        spec = getargspec(compCls.__init__)
        specDefaults = spec.defaults or ()
        initParamsDefaults = dict(zip(spec.args[-len(specDefaults):], specDefaults))
        initParamsOrder = spec.args[1:]
        result = tuple(cls._getParam(paramName, cfg, kwargs, initParamsDefaults) for paramName in initParamsOrder)
        return result

    @staticmethod
    def _getParam(paramName, cfg, kwargs, defaults):
        if paramName == 'ctx':
            return kwargs
        else:
            for value in (kwargs.get(paramName), getattr(cfg, paramName, None), defaults.get(paramName)):
                if value is not None:
                    return value

            return