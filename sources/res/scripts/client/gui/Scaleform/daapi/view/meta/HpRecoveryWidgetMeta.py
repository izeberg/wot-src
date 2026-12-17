from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class HpRecoveryWidgetMeta(VehicleMechanicWidget):

    def as_setCommandS(self, command, affectOn, duration):
        if self._isDAAPIInited():
            return self.flashObject.as_setCommand(command, affectOn, duration)

    def as_setUseCountS(self, count):
        if self._isDAAPIInited():
            return self.flashObject.as_setUseCount(count)

    def as_setProgressS(self, progress):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(progress)

    def as_setHotKeyStateS(self, isAvailable):
        if self._isDAAPIInited():
            return self.flashObject.as_setHotKeyState(isAvailable)