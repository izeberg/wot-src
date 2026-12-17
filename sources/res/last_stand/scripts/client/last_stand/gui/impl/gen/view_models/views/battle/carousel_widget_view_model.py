from gui.impl.gen.view_models.views.selectable_view_model import SelectableViewModel

class CarouselWidgetViewModel(SelectableViewModel):
    __slots__ = ('onConfirmSelection', 'onSelect', 'onDragStateChange', 'onCarouselHeightChange',
                 'onFilterSearchFieldFocus', 'onFilterSearchFieldBlur')
    NO_VEHICLE_ID = -1

    def __init__(self, properties=3, commands=8):
        super(CarouselWidgetViewModel, self).__init__(properties=properties, commands=commands)

    def getCurrentVehicleIntCD(self):
        return self._getNumber(0)

    def setCurrentVehicleIntCD(self, value):
        self._setNumber(0, value)

    def getCurrentVehicleInventoryId(self):
        return self._getNumber(1)

    def setCurrentVehicleInventoryId(self, value):
        self._setNumber(1, value)

    def getIsLocked(self):
        return self._getBool(2)

    def setIsLocked(self, value):
        self._setBool(2, value)

    def _initialize(self):
        super(CarouselWidgetViewModel, self)._initialize()
        self._addNumberProperty('currentVehicleIntCD', -1)
        self._addNumberProperty('currentVehicleInventoryId', -1)
        self._addBoolProperty('isLocked', False)
        self.onConfirmSelection = self._addCommand('onConfirmSelection')
        self.onSelect = self._addCommand('onSelect')
        self.onDragStateChange = self._addCommand('onDragStateChange')
        self.onCarouselHeightChange = self._addCommand('onCarouselHeightChange')
        self.onFilterSearchFieldFocus = self._addCommand('onFilterSearchFieldFocus')
        self.onFilterSearchFieldBlur = self._addCommand('onFilterSearchFieldBlur')