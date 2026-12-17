from __future__ import absolute_import
import weakref, BigWorld
from gui.impl.gen import R
from gui.impl import backport
from gui.shared import g_eventBus
from aih_constants import CTRL_MODE_NAME
from last_stand.gui.scaleform.genConsts.LS_BATTLE_VIEW_ALIASES import LS_BATTLE_VIEW_ALIASES
from gui.battle_control import avatar_getter
from gui.shared.event_bus import EVENT_BUS_SCOPE
from helpers.CallbackDelayer import CallbackDelayer
from messenger.proto.shared_messages import ClientActionMessage
from messenger.proto.events import g_messengerEvents
from last_stand.gui.shared.events import BattleCarouselEvent
from last_stand.gui.ls_gui_constants import VIEW_ALIAS as LS_VIEW_ALIAS

class LSVehicleSelector(object):
    __TIME_TILL_CAMERA_RETURN = 3.0
    __CALLBACK_UPDATE_PERIOD = 0.2

    def __init__(self, page):
        self.__page = weakref.proxy(page)
        self.__returnCameraDelayer = CallbackDelayer()
        self.__lastCallbackRefresh = 0
        self.__isCursorOver3dScene = False
        self.__isCursorDragging = False
        self.__vehicleSelectorHeight = 0
        self.__isVisible = False
        self.__isCarouselInFocus = False
        self.__isPrebattleMessageSent = False

    @property
    def isVisible(self):
        return self.__isVisible

    @property
    def isCarouselInFocus(self):
        return self.__isCarouselInFocus

    def start(self):
        for eventID, handler in self.__getListeners():
            g_eventBus.addListener(eventID, handler, scope=EVENT_BUS_SCOPE.BATTLE)

    def stop(self):
        for eventID, handler in self.__getListeners():
            g_eventBus.removeListener(eventID, handler, scope=EVENT_BUS_SCOPE.BATTLE)

        self.__cancelCameraReturn()

    def destroy(self):
        self.stop()
        self.__returnCameraDelayer.destroy()
        self.__page = None
        return

    def show(self):
        self.__isVisible = True
        self.__page.as_setVisibleVehicleSelectorS(True, self.__vehicleSelectorHeight)
        self.__page.app.enterGuiControlMode(LS_VIEW_ALIAS.LAST_STAND_BATTLE_PAGE, enableAiming=False)
        inputHandler = avatar_getter.getInputHandler()
        if inputHandler is not None:
            inputHandler.getTargeting().detach(False)
        self.__sendPrebattleMessage()
        return

    def hide(self, needExitGuiMode=False):
        carousel = self.__page.getComponent(LS_BATTLE_VIEW_ALIASES.CAROUSEL_WIDGET)
        if carousel:
            carousel.dispose()
        self.__isVisible = False
        self.__cancelCameraReturn()
        self.__page.as_setVisibleVehicleSelectorS(False, 0)
        if needExitGuiMode:
            self.__page.app.leaveGuiControlMode(LS_VIEW_ALIAS.LAST_STAND_BATTLE_PAGE)

    def moveSpace(self, dx, dy, dz):
        if self.__isCursorDragging:
            avatar_getter.getInputHandler().ctrl.handleMouseEvent(dx, dy, dz)
        elif self.__isCursorOver3dScene and dz:
            avatar_getter.getInputHandler().ctrl.handleMouseEvent(0, 0, dz)
            self.__refreshCameraReturnCallback()

    def notifyCursorOver3dScene(self, isOver3dScene):
        self.__isCursorOver3dScene = isOver3dScene

    def notifyCursorDragging(self, isDragging):
        if self.__isCursorDragging == isDragging:
            return
        self.__isCursorDragging = isDragging
        if isDragging:
            self.__cancelCameraReturn()
        else:
            self.__refreshCameraReturnCallback()

    def __getListeners(self):
        return (
         (
          BattleCarouselEvent.CURSOR_OVER_SCENE, self.__onCursorOver3dScene),
         (
          BattleCarouselEvent.MOUSE_MOVE, self.__onMouseMove),
         (
          BattleCarouselEvent.DRAG_STATE_CHANGE, self.__onDragStateChange),
         (
          BattleCarouselEvent.UPDATE_CAROUSEL_HEIGHT, self.__onUpdateHeight),
         (
          BattleCarouselEvent.FILTER_IN_FOCUS, self.__setFilterInFocus),
         (
          BattleCarouselEvent.FILTER_OUT_OF_FOCUS, self.__setFilterOutOfFocus))

    def __onCursorOver3dScene(self, event):
        self.notifyCursorOver3dScene(**event.ctx)

    def __onMouseMove(self, event):
        self.moveSpace(**event.ctx)

    def __onDragStateChange(self, event):
        self.notifyCursorDragging(**event.ctx)

    def __onUpdateHeight(self, event):
        self.__vehicleSelectorHeight = event.ctx.get('height', 0)
        if self.__isVisible:
            self.__page.as_setVisibleVehicleSelectorS(True, self.__vehicleSelectorHeight)

    def __setFilterInFocus(self, _):
        self.__isCarouselInFocus = True

    def __setFilterOutOfFocus(self, _):
        self.__isCarouselInFocus = False

    def __refreshCameraReturnCallback(self):
        currTime = BigWorld.time()
        if currTime - self.__lastCallbackRefresh > self.__CALLBACK_UPDATE_PERIOD:
            self.__lastCallbackRefresh = currTime
            self.__returnCameraDelayer.delayCallback(self.__TIME_TILL_CAMERA_RETURN, self.__returnCamera)

    def __cancelCameraReturn(self):
        self.__returnCameraDelayer.stopCallback(self.__returnCamera)

    @staticmethod
    def __returnCamera():
        inputHandler = avatar_getter.getInputHandler()
        if inputHandler and inputHandler.ctrl and inputHandler.ctrlModeName == CTRL_MODE_NAME.VEHICLES_SELECTION:
            inputHandler.ctrl.moveCameraToDefault()

    def __sendPrebattleMessage(self):
        if self.__isPrebattleMessageSent:
            return
        msg = R.strings.last_stand_battle.prebattle.playerSelectVehicleMessage()
        message = ClientActionMessage(msg=backport.text(msg))
        g_messengerEvents.onCustomMessage(message)
        self.__isPrebattleMessageSent = True