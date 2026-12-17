from __future__ import absolute_import
from collections import OrderedDict
from py2to3.patched_future import with_metaclass
from serialization.field import intField, strField
from serialization.serializable_component import SerializableComponent
from wrapped_reflection_framework import ReflectionMetaclass
from ..types import C11nSerializationTypes
__all__ = ('AttachmentComponent', )

class AttachmentComponent(with_metaclass(ReflectionMetaclass, SerializableComponent)):
    customType = C11nSerializationTypes.ATTACHMENT
    fields = OrderedDict((
     (
      'id', intField()),
     (
      'slotId', intField()),
     (
      'scaleFactorId', intField()),
     (
      'rotated', intField()),
     (
      'serialNumber', strField(nonXml=True))))
    __slots__ = ('id', 'slotId', 'scaleFactorId', 'rotated', 'serialNumber')

    def __init__(self, id=0, slotId=0, scaleFactorId=0, rotated=0, serialNumber=''):
        self.id = id
        self.slotId = slotId
        self.scaleFactorId = scaleFactorId
        self.rotated = rotated
        self.serialNumber = serialNumber
        super(AttachmentComponent, self).__init__()

    @property
    def isRotated(self):
        return bool(self.rotated)

    def setScaleFactorId(self, itemScaleFactorId, slotScaleFactorId):
        self.scaleFactorId = min(itemScaleFactorId, slotScaleFactorId)