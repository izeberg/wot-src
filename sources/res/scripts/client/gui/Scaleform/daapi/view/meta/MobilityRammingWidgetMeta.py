from gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget import VehicleMechanicWidget

class MobilityRammingWidgetMeta(VehicleMechanicWidget):

    def as_setProgressS(self, progress, isInstantly):
        if self._isDAAPIInited():
            return self.flashObject.as_setProgress(progress, isInstantly)

    def as_setAvailableS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setAvailable(value)