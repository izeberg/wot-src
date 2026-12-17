from gui.Scaleform.daapi.view.battle.classic.page import ClassicPage

class LastStandBattlePageMeta(ClassicPage):

    def moveSpace(self, x, y, delta):
        self._printOverrideError('moveSpace')

    def notifyCursorOver3dScene(self, isOver3dScene):
        self._printOverrideError('notifyCursorOver3dScene')

    def notifyCursorDragging(self, isDragging):
        self._printOverrideError('notifyCursorDragging')

    def as_updateDamageScreenS(self, isVisible):
        if self._isDAAPIInited():
            return self.flashObject.as_updateDamageScreen(isVisible)

    def as_setVisibleVehicleSelectorS(self, isVisible, offset):
        if self._isDAAPIInited():
            return self.flashObject.as_setVisibleVehicleSelector(isVisible, offset)

    def as_onBattleStartedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_onBattleStarted()