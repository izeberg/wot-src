from __future__ import absolute_import
import typing
from constants import UNKNOWN_ENTITY_ID

class AimedTargetInfo(typing.NamedTuple('AimedTargetInfo', (
 (
  'cameraTargetID', int),
 (
  'markerTargetID', int)))):
    __slots__ = ()

    @property
    def hasTarget(self):
        return self.cameraTargetID != UNKNOWN_ENTITY_ID or self.markerTargetID != UNKNOWN_ENTITY_ID

    @property
    def targetID(self):
        if self.cameraTargetID != UNKNOWN_ENTITY_ID:
            return self.cameraTargetID
        return self.markerTargetID


UNKNOWN_AIMED_TARGET = AimedTargetInfo(UNKNOWN_ENTITY_ID, UNKNOWN_ENTITY_ID)