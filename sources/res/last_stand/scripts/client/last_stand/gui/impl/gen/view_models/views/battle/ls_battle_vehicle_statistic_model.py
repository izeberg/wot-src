from gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_statistic_model import VehicleStatisticModel

class LsBattleVehicleStatisticModel(VehicleStatisticModel):
    __slots__ = ()

    def __init__(self, properties=25, commands=0):
        super(LsBattleVehicleStatisticModel, self).__init__(properties=properties, commands=commands)

    def getIsAbilitiesNotSet(self):
        return self._getBool(24)

    def setIsAbilitiesNotSet(self, value):
        self._setBool(24, value)

    def _initialize(self):
        super(LsBattleVehicleStatisticModel, self)._initialize()
        self._addBoolProperty('isAbilitiesNotSet', False)