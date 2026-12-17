from __future__ import absolute_import
from gui.shared.events import HasCtxEvent

class BattleCarouselEvent(HasCtxEvent):
    CURSOR_OVER_SCENE = 'onCursorOverScene'
    MOUSE_MOVE = 'onMouseMove'
    DRAG_STATE_CHANGE = 'onDragStateChange'
    UPDATE_CAROUSEL_HEIGHT = 'onCarouselHeightChange'
    FILTER_IN_FOCUS = 'onFilterInFocus'
    FILTER_OUT_OF_FOCUS = 'onFilterOutOfFocus'