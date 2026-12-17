from __future__ import absolute_import
import typing
from functools import partial
import BigWorld, CGF, Math
from debug_utils import LOG_DEBUG_DEV, LOG_WARNING
from Event import EventsSubscriber
from helpers import dependency
from ids_generators import SequenceIDGenerator
from items.components.c11n_constants import HANGER_POSTFIX
from skeletons.gui.battle_session import IBattleSessionProvider
from hot_n_cold.attachment_slot import pickAttachment
from hot_n_cold_constants import HOT_N_COLD_ATTACHMENT_PREFAB
if typing.TYPE_CHECKING:
    from typing import List, Optional, Union
    from gui.hangar_vehicle_appearance import HangarVehicleAppearance
    from Vehicle import Vehicle
    from vehicle_systems.CompoundAppearance import CompoundAppearance
SLOT_WAIT_TIMEOUT = 5.0
SLOT_POLL_INTERVAL = 0.1

def findSlotGameObject(appearance, slotId):
    gameObject = getattr(appearance, 'gameObject', None)
    if gameObject is None or not gameObject.valid:
        return
    slot = CGF.findHierarchySingleton(gameObject.spaceID).findFirstNodeByName(gameObject, str(slotId))
    if slot is not None and slot.valid:
        return slot
    else:
        return


def _aliveVehicle(vehicleID):
    vehicle = BigWorld.entities.get(vehicleID)
    if vehicle is None or vehicle.isDestroyed or not vehicle.isAlive():
        return
    return vehicle


def _vehicleAppearance(vehicleID):
    vehicle = BigWorld.entities.get(vehicleID)
    if vehicle is not None:
        return vehicle.appearance
    else:
        return


class SlotAttachment(object):

    def __init__(self):
        self.__vehicleID = None
        self.__idGen = SequenceIDGenerator()
        self.__slotId = None
        self.__hangerPrefab = None
        self.__logContext = ''
        self.__deadline = 0.0
        self.__pollCallback = None
        self.__isLoading = False
        self.__root = None
        self.__hangerRoot = None
        return

    @property
    def isPlaced(self):
        return self.__pollCallback is not None or self.__isLoading or self.__root is not None and self.__root.valid

    @property
    def isSpawned(self):
        return self.__root is not None and self.__root.valid

    @property
    def root(self):
        if self.isSpawned:
            return self.__root
        else:
            return

    def mount(self, vehicleID, slotId, logContext, hangerPrefab=None):
        self.remove()
        self.__vehicleID = vehicleID
        self.__slotId = slotId
        self.__hangerPrefab = hangerPrefab
        self.__logContext = logContext
        self.__deadline = BigWorld.time() + SLOT_WAIT_TIMEOUT
        self.__tryMount()

    def remove(self):
        if self.__pollCallback is not None:
            BigWorld.cancelCallback(self.__pollCallback)
            self.__pollCallback = None
        _ = self.__idGen.nextSequenceID
        self.__isLoading = False
        roots, self.__root, self.__hangerRoot = (self.__root, self.__hangerRoot), None, None
        for root in roots:
            if root is not None and root.valid:
                CGF.removeGameObject(root)

        return

    def __tryMount(self):
        self.__pollCallback = None
        slotGO = findSlotGameObject(_vehicleAppearance(self.__vehicleID), self.__slotId)
        if slotGO is not None:
            self.__isLoading = True
            CGF.loadAndCreatePrefabWithParent(HOT_N_COLD_ATTACHMENT_PREFAB, slotGO, Math.Vector3(0, 0, 0), partial(self.__onLoaded, self.__idGen.currSequenceID))
            LOG_DEBUG_DEV(('[HotNCold] attachment mounted, {}, attachment slot={}').format(self.__logContext, self.__slotId))
        elif BigWorld.time() > self.__deadline:
            LOG_WARNING(('[HotNCold] {}: no game object for attachment slot {} after {:.1f} s; no attachment').format(self.__logContext, self.__slotId, SLOT_WAIT_TIMEOUT))
        else:
            self.__pollCallback = BigWorld.callback(SLOT_POLL_INTERVAL, self.__tryMount)
        return

    def __mountHanger(self):
        hangerSlotId = ('{}{}').format(self.__slotId, HANGER_POSTFIX)
        hangerGO = findSlotGameObject(_vehicleAppearance(self.__vehicleID), hangerSlotId)
        if hangerGO is not None:
            CGF.loadAndCreatePrefabWithParent(self.__hangerPrefab, hangerGO, Math.Vector3(0, 0, 0), partial(self.__onHangerLoaded, self.__idGen.currSequenceID))
        return

    def __onLoaded(self, sequenceID, objects, queue):
        if sequenceID != self.__idGen.currSequenceID:
            return False
        else:
            self.__isLoading = False
            if not objects:
                return False
            self.__root = queue.gameObject(objects[0])
            if self.__hangerPrefab is not None:
                self.__mountHanger()
            return True

    def __onHangerLoaded(self, sequenceID, objects, queue):
        if sequenceID != self.__idGen.currSequenceID or not objects:
            return False
        self.__hangerRoot = queue.gameObject(objects[0])
        return True


class HotNColdAttachmentMount(object):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, vehicle):
        self.__vehicleID = vehicle.id
        self.__attachment = SlotAttachment()
        self.__slotId = None
        self.__hangerPrefab = None
        self.__isSlotPicked = False
        self.__subscriber = EventsSubscriber()
        self.__subscriber.subscribeToEvent(vehicle.events.onAppearanceReady, self.__mount)
        self.__subscriber.subscribeToEvent(vehicle.events.onAppearanceReset, self.__attachment.remove)
        self.__subscriber.subscribeToEvent(vehicle.events.onVehicleHealthChanged, self.__onHealthChanged)
        arena = self.__sessionProvider.arenaVisitor.getArenaSubscription()
        if arena is not None:
            self.__subscriber.subscribeToEvent(arena.onVehicleKilled, self.__onVehicleKilled)
        if getattr(vehicle.appearance, 'isConstructed', False):
            self.__mount()
        return

    def destroy(self):
        self.__subscriber.unsubscribeFromAllEvents()
        self.__attachment.remove()

    def __onHealthChanged(self, vehicleID_, newHealth, oldHealth_):
        if newHealth <= 0 or _aliveVehicle(self.__vehicleID) is None:
            self.__attachment.remove()
        return

    def __onVehicleKilled(self, victimID, *_args):
        if victimID == self.__vehicleID:
            self.__attachment.remove()

    def __mount(self):
        vehicle = _aliveVehicle(self.__vehicleID)
        slotId = self.__pickSlot(vehicle) if vehicle is not None else None
        if slotId is None:
            self.__attachment.remove()
        else:
            context = ('vehicle={}').format(self.__vehicleID)
            self.__attachment.mount(self.__vehicleID, slotId, context, self.__hangerPrefab)
        return

    def __pickSlot(self, vehicle):
        if not self.__isSlotPicked:
            self.__isSlotPicked = True
            self.__slotId, self.__hangerPrefab = pickAttachment(vehicle.typeDescriptor)
            LOG_DEBUG_DEV(('[HotNCold] attachment slot, vehicle={}, attachment slot={}').format(self.__vehicleID, self.__slotId))
        return self.__slotId