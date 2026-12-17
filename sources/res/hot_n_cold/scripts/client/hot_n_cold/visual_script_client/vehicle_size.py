from __future__ import absolute_import
from collections import namedtuple
import Math
from vehicle_systems.tankStructure import TankPartIndexes, getVehicleAABB
VehicleSizes = namedtuple('VehicleSizes', ('full', 'hull', 'hullCenter'))

def zeroSize():
    return Math.Vector3(0.0, 0.0, 0.0)


def boxExtent(box):
    if not box or len(box) < 2:
        return None
    low, high = box[0], box[1]
    extent = Math.Vector3(high.x - low.x, high.y - low.y, high.z - low.z)
    if extent.x == 0.0 and extent.y == 0.0 and extent.z == 0.0:
        return None
    else:
        return extent


def boxCenter(box):
    low, high = box[0], box[1]
    return Math.Vector3((low.x + high.x) * 0.5, (low.y + high.y) * 0.5, (low.z + high.z) * 0.5)


def vehicleSizes(vehicle):
    collisions = getattr(getattr(vehicle, 'appearance', None), 'collisions', None)
    full = _fullExtent(collisions)
    hullBox = _hullBox(vehicle, collisions)
    if full is None and hullBox is None:
        return
    else:
        hull, hullCenter = hullBox if hullBox is not None else (zeroSize(), zeroSize())
        return VehicleSizes(full if full is not None else zeroSize(), hull, hullCenter)


def _fullExtent(collisions):
    if collisions is None:
        return
    else:
        try:
            return boxExtent(getVehicleAABB(collisions))
        except (AttributeError, TypeError, ValueError):
            return

        return


def _hullBox(vehicle, collisions):
    box, extent = _hullPartBox(vehicle, collisions)
    if extent is None:
        return
    else:
        center = boxCenter(box)
        hullPosition = getattr(getattr(getattr(vehicle, 'typeDescriptor', None), 'chassis', None), 'hullPosition', None)
        if hullPosition is not None:
            center = Math.Vector3(center.x + hullPosition.x, center.y + hullPosition.y, center.z + hullPosition.z)
        return (
         extent, center)


def _hullPartBox(vehicle, collisions):
    if collisions is not None:
        try:
            box = collisions.getBoundingBox(TankPartIndexes.HULL)
            extent = boxExtent(box)
        except (AttributeError, TypeError, ValueError):
            extent = None

        if extent is not None:
            return (box, extent)
    hitTester = getattr(getattr(getattr(vehicle, 'typeDescriptor', None), 'hull', None), 'hitTester', None)
    box = getattr(hitTester, 'bbox', None)
    try:
        extent = boxExtent(box)
    except (AttributeError, TypeError):
        extent = None

    if extent is not None:
        return (box, extent)
    else:
        return (None, None)