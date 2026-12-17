from __future__ import absolute_import
import typing, weakref
from chat_commands_consts import MarkerType
from constants import UNKNOWN_ENTITY_ID
from events_containers.common.containers import ClientEventsContainer
from gui.battle_control.battle_constants import BATTLE_CTRL_ID, FEEDBACK_EVENT_ID
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_interfaces import IAimedTargetController
from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_models import AimedTargetInfo
from gui.shared import EVENT_BUS_SCOPE, events, g_eventBus
from gui.shared.utils.decorators import ReprInjector
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.aimed_target_ctrl.aimed_target_interfaces import IAimedTargetListener
    from gui.battle_control.controllers.feedback_adaptor import BattleFeedbackAdaptor

@ReprInjector.simple(('__cameraTargetID', 'cameraTargetID'), ('__markerTargetID', 'markerTargetID'))
class AimedTargetController(ClientEventsContainer, IAimedTargetController):

    def __init__(self, feedback):
        super(AimedTargetController, self).__init__()
        self.__cameraTargetID = UNKNOWN_ENTITY_ID
        self.__markerTargetID = UNKNOWN_ENTITY_ID
        self.__feedback = weakref.proxy(feedback)
        self.onStartControl = self._createEvent()
        self.onStopControl = self._createEvent()
        self.onAimedTargetUpdated = self._createLateEvent(self.__lateAimedTargetUpdate)

    def getControllerID(self):
        return BATTLE_CTRL_ID.AIMED_TARGET_CTRL

    def lateSubscribe(self, listener):
        self.__lateAimedTargetUpdate(listener.onAimedTargetUpdated)
        super(AimedTargetController, self).lateSubscribe(listener)

    def startControl(self, *args):
        self.__feedback.onVehicleFeedbackReceived += self.__onVehicleFeedbackReceived
        g_eventBus.addListener(events.MarkersManagerEvent.AIMED_AT_MARKER_CHANGED, self.__onAimedAtMarkerChanged, EVENT_BUS_SCOPE.BATTLE)
        self.onStartControl()

    def stopControl(self):
        self.onStopControl()
        g_eventBus.removeListener(events.MarkersManagerEvent.AIMED_AT_MARKER_CHANGED, self.__onAimedAtMarkerChanged, EVENT_BUS_SCOPE.BATTLE)
        self.__feedback = None
        self.__cameraTargetID = UNKNOWN_ENTITY_ID
        self.__markerTargetID = UNKNOWN_ENTITY_ID
        self.destroy()
        return

    def getAimedTargetInfo(self):
        return AimedTargetInfo(self.__cameraTargetID, self.__markerTargetID)

    def __lateAimedTargetUpdate(self, handler):
        handler(self.getAimedTargetInfo())

    def __onVehicleFeedbackReceived(self, eventID, entityID, value):
        if eventID != FEEDBACK_EVENT_ID.ENTITY_IN_FOCUS:
            return
        self.__setCameraTarget(entityID if value.isInFocus else UNKNOWN_ENTITY_ID)

    def __onAimedAtMarkerChanged(self, event):
        targetID, markerType, _ = event.getAimedAtMarker()
        isVehicleMarker = markerType == MarkerType.VEHICLE_MARKER_TYPE
        self.__setMarkerTarget(targetID if isVehicleMarker else UNKNOWN_ENTITY_ID)

    def __setCameraTarget(self, entityID):
        if self.__cameraTargetID == entityID:
            return
        self.__cameraTargetID = entityID
        self.onAimedTargetUpdated(self.getAimedTargetInfo())

    def __setMarkerTarget(self, entityID):
        if self.__markerTargetID == entityID:
            return
        self.__markerTargetID = entityID
        self.onAimedTargetUpdated(self.getAimedTargetInfo())