from __future__ import absolute_import
import math, typing
from future.utils import viewitems, viewvalues
import nations
from adisp import adisp_process
from gui import DialogsInterface
from gui.Scaleform.daapi.view.dialogs.confirm_customization_item_dialog_meta import ConfirmC11nSellMeta
from gui.Scaleform.daapi.view.lobby.event_boards.event_helpers import LEVELS_RANGE
from gui.Scaleform.genConsts.CONTEXT_MENU_HANDLER_TYPE import CONTEXT_MENU_HANDLER_TYPE
from gui.Scaleform.locale.TOOLTIPS import TOOLTIPS
from gui.impl import backport
from gui.impl.gen import R
from gui.shared import event_dispatcher
from helpers import dependency
from helpers.i18n import makeString as _ms
from gui.Scaleform.daapi.view.lobby.storage.storage_helpers import createStorageDefVO, customizationPreview, getAvailableForSellCustomizationCount
from gui.Scaleform.daapi.view.lobby.storage.storage_helpers import isCustomizationAvailableForSell
from gui.Scaleform.daapi.view.lobby.customization.shared import getSuitableText, isC11nEnabled
from gui.Scaleform.daapi.view.meta.StorageCategoryCustomizationViewMeta import StorageCategoryCustomizationViewMeta
from gui.shared.formatters import getItemPricesVO
from gui.shared.gui_items import GUI_ITEM_TYPE
from gui.shared.utils.requesters.ItemsRequester import REQ_CRITERIA
from gui.shared.utils.functions import makeTooltip
from skeletons.gui.customization import ICustomizationService
from shared_utils import CONST_CONTAINER
if typing.TYPE_CHECKING:
    from typing import Optional
    from gui.shared.gui_items.customization.c11n_items import Customization

class _CustomizationFilterBit(CONST_CONTAINER):
    STYLE = 1
    PAINT = 2
    CAMOUFLAGE = 4
    PROJECTION_DECAL = 8
    EMBLEM = 16
    PERSONAL_NUMBER = 32
    MODIFICATION = 64
    ATTACHMENT = 128
    STAT_TRACKER = 256


_TYPE_BIT_TO_CUSTOMIZATION_TYPE_MAP = {_CustomizationFilterBit.STYLE: (
                                 GUI_ITEM_TYPE.STYLE,), 
   _CustomizationFilterBit.PAINT: (
                                 GUI_ITEM_TYPE.PAINT,), 
   _CustomizationFilterBit.CAMOUFLAGE: (
                                      GUI_ITEM_TYPE.CAMOUFLAGE,), 
   _CustomizationFilterBit.PROJECTION_DECAL: (
                                            GUI_ITEM_TYPE.PROJECTION_DECAL,), 
   _CustomizationFilterBit.EMBLEM: (
                                  GUI_ITEM_TYPE.EMBLEM,), 
   _CustomizationFilterBit.PERSONAL_NUMBER: (
                                           GUI_ITEM_TYPE.PERSONAL_NUMBER, GUI_ITEM_TYPE.INSCRIPTION), 
   _CustomizationFilterBit.MODIFICATION: (
                                        GUI_ITEM_TYPE.MODIFICATION,), 
   _CustomizationFilterBit.ATTACHMENT: (
                                      GUI_ITEM_TYPE.ATTACHMENT,), 
   _CustomizationFilterBit.STAT_TRACKER: (
                                        GUI_ITEM_TYPE.STAT_TRACKER,)}
_CUSTOMIZATION_ITEM_TYPES = (
 GUI_ITEM_TYPE.STYLE,
 GUI_ITEM_TYPE.ATTACHMENT,
 GUI_ITEM_TYPE.STAT_TRACKER,
 GUI_ITEM_TYPE.PAINT,
 GUI_ITEM_TYPE.CAMOUFLAGE,
 GUI_ITEM_TYPE.PROJECTION_DECAL,
 GUI_ITEM_TYPE.EMBLEM,
 GUI_ITEM_TYPE.PERSONAL_NUMBER,
 GUI_ITEM_TYPE.INSCRIPTION,
 GUI_ITEM_TYPE.MODIFICATION)
_TYPE_FILTER_ITEMS = [
 {'filterValue': _CustomizationFilterBit.STYLE, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.style.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.style())},
 {'filterValue': _CustomizationFilterBit.ATTACHMENT, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.attachments.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.attachments())},
 {'filterValue': _CustomizationFilterBit.STAT_TRACKER, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.statTrackers.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.statTrackers())},
 {'filterValue': _CustomizationFilterBit.PAINT, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.paints.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.paints())},
 {'filterValue': _CustomizationFilterBit.CAMOUFLAGE, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.camouflage.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.camouflage())},
 {'filterValue': _CustomizationFilterBit.PROJECTION_DECAL, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.decals.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.decals())},
 {'filterValue': _CustomizationFilterBit.EMBLEM, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.emblems.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.emblems())},
 {'filterValue': _CustomizationFilterBit.PERSONAL_NUMBER, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.text.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.text())},
 {'filterValue': _CustomizationFilterBit.MODIFICATION, 
    'selected': False, 
    'tooltip': makeTooltip(body=backport.text(R.strings.tooltips.customization.storage.filters.effects.title())), 
    'icon': backport.image(R.images.gui.maps.icons.storage.filters.effects())}]
_TABS_SORT_ORDER = {GUI_ITEM_TYPE.ATTACHMENT: 1, 
   GUI_ITEM_TYPE.STAT_TRACKER: 2, 
   GUI_ITEM_TYPE.PAINT: 4, 
   GUI_ITEM_TYPE.CAMOUFLAGE: 5, 
   GUI_ITEM_TYPE.PROJECTION_DECAL: 6, 
   GUI_ITEM_TYPE.EMBLEM: 7, 
   GUI_ITEM_TYPE.PERSONAL_NUMBER: 8, 
   GUI_ITEM_TYPE.INSCRIPTION: 9, 
   GUI_ITEM_TYPE.MODIFICATION: 10}

class _VehiclesFilter(object):

    def __init__(self, invVehicles):
        self.vehicles = {nation:{level:[] for level in LEVELS_RANGE} for nation in nations.MAP}
        self._vehiclesByCD = {}
        for vehicle in invVehicles:
            vehicleType = vehicle.descriptor.type
            self.vehicles[vehicleType.customizationNationID][vehicle.level].append(vehicle)
            self._vehiclesByCD[vehicleType.compactDescr] = vehicle

    def getVehicles(self, item):
        nationsVeh, levels = self.__getNationsAndLevels(item)
        for nation in nationsVeh:
            for level in levels:
                for vehicle in self.vehicles[nation][level]:
                    yield vehicle

    def getInstallCandidates(self, item):
        itemFilter = item.descriptor.filter
        include = itemFilter.include if itemFilter is not None else None
        if not include or not all(node.vehicles for node in include):
            for vehicle in self.getVehicles(item):
                yield vehicle

            return
        seen = set()
        for node in include:
            for vehCD in node.vehicles:
                vehicle = self._vehiclesByCD.get(vehCD)
                if vehicle is not None and vehCD not in seen:
                    seen.add(vehCD)
                    yield vehicle

        return

    @staticmethod
    def __getNationsAndLevels(item):
        itemFilter = item.descriptor.filter
        levels = []
        nationsVeh = []
        if itemFilter is not None and itemFilter.include:
            for node in itemFilter.include:
                if node.levels:
                    levels += node.levels
                if node.nations:
                    nationsVeh += node.nations

        levels = levels or LEVELS_RANGE
        nationsVeh = nationsVeh or nations.MAP.keys()
        return (nationsVeh, levels)


def _getCustomizationCriteria(invVehicles):

    def criteria(item):
        if item.isVehicleBound:
            boundVehicles = item.getBoundVehicles()
            if boundVehicles:
                inventoryVehicles = set(vehicle.intCD for vehicle in invVehicles.getVehicles(item))
                return not boundVehicles.issubset(inventoryVehicles)
        return all(not item.mayInstall(vehicle) for vehicle in invVehicles.getInstallCandidates(item))

    return criteria


class StorageCategoryCustomizationView(StorageCategoryCustomizationViewMeta):
    _service = dependency.descriptor(ICustomizationService)
    filterItems = _TYPE_FILTER_ITEMS

    def __init__(self, *args, **kwargs):
        super(StorageCategoryCustomizationView, self).__init__(*args, **kwargs)
        self.__vehiclesFilter = None
        self.__vehiclesFilterSource = None
        return

    def _dispose(self):
        self.__vehiclesFilter = None
        self.__vehiclesFilterSource = None
        super(StorageCategoryCustomizationView, self)._dispose()
        return

    @dependency.replace_none_kwargs(c11nService=ICustomizationService)
    def navigateToCustomization(self, c11nService=None):
        if isC11nEnabled():
            c11nService.showCustomization()
        else:
            event_dispatcher.showHangar()

    @adisp_process
    def sellCustomizationItem(self, itemCD, vehicleCD=None):
        item = self._itemsCache.items.getItemByCD(int(itemCD))
        vehicleCD = int(vehicleCD) if vehicleCD is not None and not math.isnan(vehicleCD) else None
        vehicle = self._itemsCache.items.getItemByCD(vehicleCD) if vehicleCD is not None else None
        inventoryCount = getAvailableForSellCustomizationCount(item, vehicleCD)
        yield DialogsInterface.showDialog(ConfirmC11nSellMeta(item.intCD, inventoryCount, self.__sellItem, vehicle=vehicle))
        return

    def __sellItem(self, itemCD, count, vehicle):
        item = self._itemsCache.items.getItemByCD(itemCD)
        self._service.sellItem(item, count, vehicle=vehicle)

    def previewItem(self, itemCD, vehicleCD):
        vehicleCD = int(vehicleCD) if vehicleCD is not None and not math.isnan(vehicleCD) else None
        customizationPreview(itemCD=int(itemCD), vehicleCD=vehicleCD)
        return

    def scrolledToBottom(self):
        pass

    def _getClientSectionKey(self):
        return 'storage_customization'

    def _getFilteredCriteria(self):
        criteria = super(StorageCategoryCustomizationView, self)._getFilteredCriteria()
        typeIds = []
        for bit, customizationType in viewitems(_TYPE_BIT_TO_CUSTOMIZATION_TYPE_MAP):
            if self._filterMask & bit:
                typeIds += customizationType

        if typeIds:
            criteria |= REQ_CRITERIA.ITEM_TYPES(*typeIds)
        return criteria

    def _getItemTypeID(self):
        return _CUSTOMIZATION_ITEM_TYPES

    def _getRequestCriteria(self, invVehicles):
        criteria = REQ_CRITERIA.CUSTOMIZATION.FULL_INVENTORY
        if invVehicles:
            criteria |= REQ_CRITERIA.CUSTOM(_getCustomizationCriteria(self.__getVehiclesFilter(invVehicles)))
        return criteria

    def __getVehiclesFilter(self, invVehicles):
        if self.__vehiclesFilter is None or self.__vehiclesFilterSource is not invVehicles:
            self.__vehiclesFilter = _VehiclesFilter(invVehicles)
            self.__vehiclesFilterSource = invVehicles
        return self.__vehiclesFilter

    def _getInvVehicleCriteria(self):
        criteria = REQ_CRITERIA.INVENTORY
        criteria |= ~REQ_CRITERIA.VEHICLE.IS_OUTFIT_LOCKED
        criteria |= ~REQ_CRITERIA.VEHICLE.IS_STORAGE_HIDDEN
        criteria |= ~REQ_CRITERIA.VEHICLE.BATTLE_ROYALE
        criteria |= ~REQ_CRITERIA.VEHICLE.MAPS_TRAINING
        criteria |= ~REQ_CRITERIA.VEHICLE.EVENT_BATTLE
        return criteria

    def _getVoList(self):
        totalItems = self._getItemList()
        filterCriteria = self._getFilteredCriteria()
        dataProviderVoItemsList = []
        self._currentCount = 0
        self._totalCount = 0
        for item in sorted(viewvalues(totalItems), key=self._getItemSortKey):
            itemVoList = self._getVoListForItem(item)
            self._totalCount += self._calcItemsCount(itemVoList)
            if filterCriteria(item):
                dataProviderVoItemsList += itemVoList

        self._currentCount = self._calcItemsCount(dataProviderVoItemsList)
        return dataProviderVoItemsList

    def _calcItemsCount(self, itemList):
        return sum((item['count'] if 1 else 1) for item in itemList if not item['isRentable'])

    def _getVoListForItem(self, item):
        if not item.isVehicleBound:
            voList = [
             self._getVO(item)]
        else:
            voList = []
            vehiclesFilter = self.__getVehiclesFilter(self._invVehicles)
            if item.boundInventoryCount() > 0:
                inventoryVehicles = tuple(vehiclesFilter.getVehicles(item))
                vehicleDiff = item.getBoundVehicles().difference(vehicle.intCD for vehicle in inventoryVehicles)
                voList = [ self._getVO(item, vehicle) for vehicle in vehicleDiff if item.boundInventoryCount(vehicle) ]
            if item.inventoryCount > 0 and all(not item.mayInstall(vehicle) for vehicle in vehiclesFilter.getInstallCandidates(item)):
                voList.append(self._getVO(item))
        return voList

    def _getVO(self, item, vehicleCD=None):
        priceVO = getItemPricesVO(item.getSellPrice())[0]
        title = item.userName
        tooltipKey = TOOLTIPS.getItemBoxTooltip(item.itemTypeName)
        if tooltipKey:
            title = _ms(tooltipKey, group=item.userType, value=item.userName)
        if item.itemTypeID == GUI_ITEM_TYPE.PROJECTION_DECAL:
            formfactor = item.formfactor
        else:
            formfactor = ''
        icon = item.icon
        levelIcon = ''
        if vehicleCD is None:
            count = item.inventoryCount
            vehicle = None
        else:
            vehicle = self._itemsCache.items.getItemByCD(vehicleCD)
            count = item.boundInventoryCount(vehicleCD)
        if item.isProgressive:
            if item.isProgressionRewindEnabled:
                levelIcon = backport.image(R.images.gui.maps.icons.customization.progression_rewind())
                level = item.getProgressionLevel(vehicle)
                if level > 0:
                    icon = item.iconUrlByProgressionLevel(level)
            else:
                level = item.getProgressionLevel(vehicle)
                if level > 0:
                    if item.itemTypeID == GUI_ITEM_TYPE.STYLE:
                        levelIconPath = R.images.gui.maps.icons.customization.progression_styles.icons
                    else:
                        levelIconPath = R.images.gui.maps.icons.customization.progression_icons
                    levelIcon = backport.image(levelIconPath.dyn(('level_{}').format(level))())
                    if item.itemTypeID == GUI_ITEM_TYPE.PROJECTION_DECAL:
                        icon = item.previewIconUrlByProgressionLevel(level)
                    else:
                        icon = item.iconUrlByProgressionLevel(level)
        isAvailableForSell = isCustomizationAvailableForSell(item, vehicleCD)
        isPreviewAvailable = item.itemTypeID == GUI_ITEM_TYPE.STYLE
        rarity = item.rarity
        hasRarity = bool(rarity)
        rarityIcon = ''
        rarityBackground = ''
        if hasRarity:
            rarityIcon = backport.image(R.images.gui.maps.icons.customization.rarity.sign.s52x52.dyn(rarity)())
            rarityBackground = backport.image(R.images.gui.maps.icons.customization.rarity.glow.s360x270.dyn(rarity)())
        vo = createStorageDefVO(itemID=item.intCD, title=title, description=self._getSuitableText(item, vehicleCD), count=count, price=priceVO if isAvailableForSell else None, image=icon, imageAlt='altimage', contextMenuId=CONTEXT_MENU_HANDLER_TYPE.STORAGE_CUSTOMZIZATION_ITEM, enabled=isAvailableForSell)
        vo.update({'previewAvailable': isPreviewAvailable, 
           'previewTooltip': backport.text(R.strings.storage.stylePreview.tooltip()), 
           'progressiveLevelIcon': levelIcon, 
           'formfactor': formfactor, 
           'vehicleCD': vehicleCD, 
           'isWideImage': item.isWide(), 
           'isRentable': item.isRentable, 
           'rarityIcon': rarityIcon, 
           'rarityBackground': rarityBackground, 
           'hasRarity': hasRarity})
        return vo

    def _getItemSortKey(self, item):
        return (
         (0 if item.is3D else 3) if item.itemTypeID == GUI_ITEM_TYPE.STYLE else _TABS_SORT_ORDER[item.itemTypeID],
         item.userName)

    def _getSuitableText(self, item, vehicleCD):
        if item.itemTypeID == GUI_ITEM_TYPE.ATTACHMENT:
            return backport.text(R.strings.storage.card.attachment.hover.partOfBundle.label(), bundleName=item.groupUserName)
        else:
            text = backport.text(R.strings.storage.customizationSuitable.label())
            if vehicleCD is None:
                if not item.descriptor.filter or not item.descriptor.filter.include:
                    text = backport.text(R.strings.storage.customizationSuitableForAll.label())
                else:
                    text += getSuitableText(item)
            else:
                text += self._itemsCache.items.getItemByCD(vehicleCD).shortUserName
            return text