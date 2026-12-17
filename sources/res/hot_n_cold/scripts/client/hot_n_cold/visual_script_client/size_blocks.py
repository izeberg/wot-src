from __future__ import absolute_import
import typing
from constants import IS_DEVELOPMENT, IS_VS_EDITOR
from debug_utils import LOG_DEBUG_DEV
from visual_script.block import Block
from visual_script.misc import ASPECT
from visual_script.slot_types import SLOT_TYPE
from visual_script.vehicle_blocks import VehicleMeta
if not IS_VS_EDITOR:
    from hot_n_cold.visual_script_client.vehicle_size import vehicleSizes, zeroSize
    from vehicle_systems.vehicle_composition import findParentVehicle
if typing.TYPE_CHECKING:
    from typing import Optional

class GetVehicleAABBSize(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(GetVehicleAABBSize, self).__init__(*args, **kwargs)
        self._in = self._makeEventInputSlot('in', self._execute)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._gameObject = self._makeDataInputSlot('gameObject', SLOT_TYPE.GAME_OBJECT)
        self._out = self._makeEventOutputSlot('out')
        self._failure = self._makeEventOutputSlot('failure')
        self._fullSize = self._makeDataOutputSlot('fullSize', SLOT_TYPE.VECTOR3, None)
        self._hullSize = self._makeDataOutputSlot('hullSize', SLOT_TYPE.VECTOR3, None)
        self._hullCenter = self._makeDataOutputSlot('hullCenter', SLOT_TYPE.VECTOR3, None)
        return

    def _execute(self):
        vehicle = self.__vehicle()
        sizes = vehicleSizes(vehicle) if vehicle is not None else None
        if sizes is None:
            self._fullSize.setValue(zeroSize())
            self._hullSize.setValue(zeroSize())
            self._hullCenter.setValue(zeroSize())
            self._failure.call()
            return
        else:
            self._fullSize.setValue(sizes.full)
            self._hullSize.setValue(sizes.hull)
            self._hullCenter.setValue(sizes.hullCenter)
            if IS_DEVELOPMENT:
                LOG_DEBUG_DEV(('[HotNCold] vehicle size, vehicle={}, full={}, hull={}, hullCenter={}').format(vehicle.id, tuple(sizes.full), tuple(sizes.hull), tuple(sizes.hullCenter)))
            self._out.call()
            return

    def __vehicle(self):
        if self._vehicle.hasValue():
            return self._vehicle.getValue()
        else:
            if self._gameObject.hasValue():
                return findParentVehicle(self._gameObject.getValue())
            return

    @classmethod
    def blockAspects(cls):
        return [ASPECT.CLIENT, ASPECT.HANGAR]