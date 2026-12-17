from __future__ import absolute_import
import json, typing, CGF, ResMgr
from GenericComponents import Sequence
from debug_utils import LOG_CURRENT_EXCEPTION, LOG_DEBUG_DEV, LOG_WARNING
from helpers import dependency
from hot_n_cold.cgf.glow_blend import readGlowParams
from hot_n_cold.skeletons.hangar_preview import IHotNColdHangarPreview
from hot_n_cold_common.cgf_components import CustomEmissionComponent
from hot_n_cold_constants import COLD_LEVEL, HOT_N_COLD_STATE_MACHINE_PREFAB
if typing.TYPE_CHECKING:
    from typing import Dict, Iterator
_GLOW = 'script::CustomEmissionComponent'
_LEVEL = 'script::HotNColdStateLevelComponent'
_LAYER_BLEND = 0.3

class _AuthoredGlow(object):

    def __init__(self, values):
        self.__dict__.update(values)


def _componentDefaults():
    return {prop.name:prop.metadata['value'] for prop in getattr(CustomEmissionComponent, '__meta')}


def _asValue(value):
    if isinstance(value, dict) and 'x' in value:
        return tuple(float(value[axis]) for axis in 'xyzw' if axis in value)
    return value


def _walk(node):
    yield node
    for child in node.get('children', ()):
        for found in _walk(child):
            yield found


def readStateGlows(text):
    defaults = _componentDefaults()
    glows = {}
    for node in _walk(json.loads(text).get('objects', {})):
        components = node.get('components', {})
        if _GLOW not in components or _LEVEL not in components:
            continue
        values = dict(defaults)
        values.update((name, _asValue(value)) for name, value in components[_GLOW].items())
        glows[int(components[_LEVEL].get('level', COLD_LEVEL))] = readGlowParams(_AuthoredGlow(values))

    return glows


def loadStateGlows():
    ResMgr.purge(HOT_N_COLD_STATE_MACHINE_PREFAB, True)
    return readStateGlows(ResMgr.openSection(HOT_N_COLD_STATE_MACHINE_PREFAB).asBinary)


def attachmentLayerName(level):
    if level == COLD_LEVEL:
        return 'cold'
    return ('hot_{}').format(level)


def _setAttachmentLayer(look, layer):
    root = look.attachmentRoot
    if root is None:
        return
    else:
        for sequence in CGF.findInHierarchyWithComponent(root, Sequence, includingRoot=True):
            sequence.requestLayerChangeByName(layer, _LAYER_BLEND)

        return


@dependency.replace_none_kwargs(preview=IHotNColdHangarPreview)
def showHangarLevel(level, preview=None):
    look = preview.look
    if not look.isShown:
        LOG_WARNING(("[HotNCold] hangar level {} ignored: Hot'n'Cold is not shown in the hangar").format(level))
        return
    try:
        glows = loadStateGlows()
    except Exception:
        LOG_CURRENT_EXCEPTION()
        LOG_WARNING(('[HotNCold] could not read the state looks from {}; hangar level {} ignored').format(HOT_N_COLD_STATE_MACHINE_PREFAB, level))
        return

    if level not in glows:
        LOG_WARNING(('[HotNCold] no state with level {} in {}; levels: {}').format(level, HOT_N_COLD_STATE_MACHINE_PREFAB, sorted(glows)))
        return
    look.writeGlow(glows[level])
    _setAttachmentLayer(look, attachmentLayerName(level))
    LOG_DEBUG_DEV(('[HotNCold] hangar level={}').format(level))