from __future__ import absolute_import
import BigWorld
from debug_utils import LOG_DEBUG_DEV
from Event import EventsSubscriber
from visual_script.block import Block
from visual_script.misc import ASPECT, errorVScript
from visual_script.slot_types import SLOT_TYPE
from visual_script.vehicle_blocks import VehicleMeta

class OnVehicleKilled(Block, VehicleMeta):

    def __init__(self, *args, **kwargs):
        super(OnVehicleKilled, self).__init__(*args, **kwargs)
        self._in = self._makeEventInputSlot('in', self._execute)
        self._vehicle = self._makeDataInputSlot('vehicle', SLOT_TYPE.VEHICLE)
        self._out = self._makeEventOutputSlot('out')
        self._onKilled = self._makeEventOutputSlot('onKilled')
        self.__vehicleID = None
        self.__subscriber = EventsSubscriber()
        return

    def _execute(self):
        vehicle = self._vehicle.getValue()
        if vehicle is None:
            errorVScript(self, 'No vehicle: its death is not followed.')
            return
        else:
            self.__vehicleID = vehicle.id
            if not vehicle.isAlive():
                self.__killed()
                return
            self.__subscriber.subscribeToEvent(BigWorld.player().arena.onVehicleKilled, self.__onVehicleKilled)
            self._out.call()
            return

    def onFinishScript(self):
        self.__subscriber.unsubscribeFromAllEvents()

    def __onVehicleKilled(self, victimID, *_args):
        if victimID == self.__vehicleID:
            self.__subscriber.unsubscribeFromAllEvents()
            self.__killed()

    def __killed(self):
        LOG_DEBUG_DEV(('[HotNCold] vehicle killed, vehicle={}').format(self.__vehicleID))
        self._onKilled.call()

    @classmethod
    def blockAspects(cls):
        return [ASPECT.CLIENT]