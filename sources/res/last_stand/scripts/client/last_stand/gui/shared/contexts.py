from __future__ import absolute_import
from gui.shared.items_parameters import params_helper
from gui.shared.tooltips.contexts import CarouselContext, TankSetupParamContext
from helpers import dependency
from skeletons.gui.shared import IItemsCache

@dependency.replace_none_kwargs(itemsCache=IItemsCache)
def removeVehicleConsumables(vehicle, itemsCache=None):
    if itemsCache is None:
        return
    else:
        vehicle = itemsCache.items.getLayoutsVehicleCopy(vehicle)
        vehicle.consumables.setLayout(*([None] * len(vehicle.consumables.layout)))
        vehicle.consumables.setInstalled(*([None] * len(vehicle.consumables.installed)))
        return vehicle


class EventVehicleContext(CarouselContext):

    def __init__(self, fieldsToExclude=None):
        super(EventVehicleContext, self).__init__(fieldsToExclude)
        self.__isShort = False

    def buildItem(self, intCD, isShort=False):
        self.__isShort = isShort
        return self.itemsCache.items.getItemByCD(int(intCD))

    def getParams(self):
        return {'isShort': self.__isShort}


class LSTankSetupParamContext(TankSetupParamContext):

    def getComparator(self):
        vehicleAfterInstall = self._getItem()
        if vehicleAfterInstall is None:
            return
        else:
            vehicle = removeVehicleConsumables(vehicleAfterInstall)
            return params_helper.similarCrewComparator(vehicle)