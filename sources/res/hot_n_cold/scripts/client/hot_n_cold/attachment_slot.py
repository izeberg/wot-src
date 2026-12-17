from __future__ import absolute_import, division
import math, typing
from items.components.c11n_constants import SLOT_TYPE_NAMES, AttachmentSize, AttachmentType
from items.readers.shared_readers import getHangerFromId
if typing.TYPE_CHECKING:
    from typing import Iterator, Optional, Tuple, Union
    from Math import Vector3
    from items.components.shared_components import AttachmentSlotDescription
    from items.vehicle_items import Gun, Hull, Turret
    from items.vehicles import VehicleDescriptor
_SLOT_SIZES = frozenset((AttachmentSize.SMALL, AttachmentSize.MEDIUM, AttachmentSize.LARGE))
_SIDE_SLOT_SIZES = frozenset((AttachmentSize.MEDIUM, AttachmentSize.LARGE))
_YAW_TOLERANCE = math.pi / 4

def pickAttachment(vehicleDescr):
    slot = _pickSlot(vehicleDescr)
    if slot is None:
        return (None, None)
    else:
        return (
         slot.slotId, _hangerPrefab(slot))


def _pickSlot(vehicleDescr):
    hullSideSlot = None
    for slot in _candidateSlots(vehicleDescr.hull):
        if _isBack(slot):
            return slot
        if hullSideSlot is None and _isSide(slot) and slot.size in _SIDE_SLOT_SIZES:
            hullSideSlot = slot

    for part in (vehicleDescr.turret, vehicleDescr.gun):
        for slot in _candidateSlots(part):
            if _isBack(slot):
                return slot

    return hullSideSlot


def _hangerPrefab--- This code section failed: ---

 L.  48         0  LOAD_FAST             0  'slot'
                3  LOAD_ATTR             0  'hangerId'
                6  POP_JUMP_IF_FALSE    24  'to 24'
                9  LOAD_GLOBAL           1  'getHangerFromId'
               12  LOAD_FAST             0  'slot'
               15  LOAD_ATTR             0  'hangerId'
               18  CALL_FUNCTION_1       1  None
               21  JUMP_FORWARD          3  'to 27'
               24  LOAD_CONST               None
             27_0  COME_FROM            21  '21'
               27  STORE_FAST            1  'hanger'

 L.  49        30  LOAD_FAST             1  'hanger'
               33  POP_JUMP_IF_FALSE    55  'to 55'
               36  LOAD_FAST             1  'hanger'
               39  LOAD_ATTR             3  'get'
               42  LOAD_CONST               'modelName'
               45  CALL_FUNCTION_1       1  None
               48  JUMP_IF_TRUE_OR_POP    58  'to 58'
               51  LOAD_CONST               None
               54  RETURN_END_IF    
             55_0  COME_FROM            48  '48'
             55_1  COME_FROM            33  '33'
               55  LOAD_CONST               None
               58  RETURN_VALUE     

Parse error at or near `RETURN_END_IF' instruction at offset 54


def _candidateSlots(part):
    for slot in part.slotsAnchors:
        if slot.type == SLOT_TYPE_NAMES.ATTACHMENT and not slot.hiddenForUser and slot.applyType == AttachmentType.UNIVERSAL and slot.size in _SLOT_SIZES:
            yield slot


def _isBack(slot):
    return abs(_yaw(slot.rotation) + math.pi / 2) < _YAW_TOLERANCE and slot.position.z < 0


def _isSide(slot):
    yaw = abs(_yaw(slot.rotation))
    return yaw < _YAW_TOLERANCE or yaw > math.pi - _YAW_TOLERANCE


def _yaw(rotation):
    yaw = rotation.y + (math.pi if abs(rotation.x) > math.pi / 2 else 0.0)
    return math.atan2(math.sin(yaw), math.cos(yaw))# Decompile failed :(