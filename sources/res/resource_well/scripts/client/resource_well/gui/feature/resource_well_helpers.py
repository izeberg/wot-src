from __future__ import absolute_import
import logging, typing
from future.utils import iteritems, itervalues
from account_helpers import AccountSettings
from account_helpers.AccountSettings import ResourceWell
from gui.impl.auxiliary.vehicle_helper import fillVehicleInfo
from gui.shared.gui_items import GUI_ITEM_TYPE
from helpers import dependency, time_utils
from items import parseIntCompactDescr
from items.components.c11n_constants import CustomizationType
from items.customizations import AttachmentComponent, CustomizationOutfit
from resource_well.gui.feature.constants import CHANNEL_NAME_PREFIX, PurchaseMode
from resource_well.gui.impl.gen.view_models.views.lobby.enums import EventMode, ProductType
from resource_well.gui.impl.gen.view_models.views.lobby.vehicle_counter_model import VehicleCounterModel
from resource_well_common.feature_constants import RESOURCE_WELL_FORBIDDEN_TOKEN
from shared_utils import findFirst, first
from skeletons.gui.customization import ICustomizationService
from skeletons.gui.resource_well import IResourceWellController
from skeletons.gui.shared import IItemsCache
from skeletons.gui.shared.gui_items import IGuiItemsFactory
if typing.TYPE_CHECKING:
    from typing import Dict, Optional, List
    from gui.shared.gui_items.customization.c11n_items import Customization, Style
    from gui.shared.gui_items.Vehicle import Vehicle
    from resource_well.gui.impl.gen.view_models.views.lobby.well_panel_model import WellPanelModel
    from vehicle_outfit.outfit import Outfit
_logger = logging.getLogger(__name__)
_PurchaseModeToEventModeMap = {PurchaseMode.ONE_SERIAL_PRODUCT: EventMode.ONE_SERIAL_PRODUCT, 
   PurchaseMode.SEQUENTIAL_PRODUCT: EventMode.SEQUENTIAL_PRODUCT, 
   PurchaseMode.TWO_PARALLEL_PRODUCTS: EventMode.TWO_PARALLEL_PRODUCTS}
_CustomizationTypeToProductTypeMap = {CustomizationType.STYLE: ProductType.STYLE, 
   CustomizationType.ATTACHMENT: ProductType.ATTACHMENT}

def convertPurchaseToEventMode(mode):
    return _PurchaseModeToEventModeMap.get(mode, EventMode.ONE_SERIAL_PRODUCT)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def isEventEndingsSoon(resourceWell=None):
    return resourceWell.config.remindTime <= time_utils.getServerUTCTime()


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getForbiddenAccountToken(resourceWell=None):
    return RESOURCE_WELL_FORBIDDEN_TOKEN.format(resourceWell.config.season)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getRewardProductType(rewardID, resourceWell=None):
    serialItemCD = resourceWell.getRewardSerialItemCD(rewardID)
    if serialItemCD is None:
        return ProductType.NONE
    else:
        _, itemType, _ = parseIntCompactDescr(serialItemCD)
        return _CustomizationTypeToProductTypeMap.get(itemType, ProductType.NONE)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController, c11nService=ICustomizationService)
def getRewardSerialItem(rewardID, resourceWell=None, c11nService=None):
    serialItemCD = resourceWell.getRewardSerialItemCD(rewardID)
    if serialItemCD is not None:
        return c11nService.getItemByCD(serialItemCD)
    else:
        return


@dependency.replace_none_kwargs(resourceWell=IResourceWellController, itemsCache=IItemsCache)
def getSerialNumber(rewardID, resourceWell=None, itemsCache=None):
    serialItemCD = resourceWell.getRewardSerialItemCD(rewardID)
    serialNumber = None
    if serialItemCD is not None:
        serialNumber = itemsCache.items.inventory.getC11nSerialNumber(itemCD=serialItemCD)
    return serialNumber or ''


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getNextSerialRewardID(rewardID, resourceWell=None):
    mode = resourceWell.getPurchaseMode()
    if mode is not PurchaseMode.SEQUENTIAL_PRODUCT:
        return
    else:
        result = findFirst(lambda item: item[1].availableAfter == rewardID, iteritems(resourceWell.config.rewards))
        if result is not None:
            return result[0]
        return


@dependency.replace_none_kwargs(resourceWell=IResourceWellController, c11nService=ICustomizationService)
def getRewardStyle(rewardID, resourceWell=None, c11nService=None):
    styleID = resourceWell.getRewardStyleID(rewardID)
    if styleID is None:
        return
    else:
        return c11nService.getItemByID(GUI_ITEM_TYPE.STYLE, styleID)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getRewardVehicleCustomization(rewardID, resourceWell=None):
    rewardConfig = resourceWell.config.getRewardConfig(rewardID)
    vehicle = first(itervalues(rewardConfig.bonus.get('vehicles') or {}), {})
    return vehicle.get('customization') or {}


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getRewardAttachments(rewardID, resourceWell=None):
    customization = getRewardVehicleCustomization(rewardID, resourceWell=resourceWell)
    return [ AttachmentComponent(id=attachment['id'], slotId=attachment['slotId'], scaleFactorId=attachment.get('scaleFactorId', 0)) for attachment in customization.get('attachments', ())
           ]


@dependency.replace_none_kwargs(c11nService=ICustomizationService, itemsFactory=IGuiItemsFactory)
def getRewardPreviewOutfit(rewardID, vehicle, c11nService=None, itemsFactory=None):
    vehicleCD = vehicle.descriptor.makeCompactDescr()
    styleID = getRewardVehicleCustomization(rewardID).get('styleId')
    style = c11nService.getItemByID(GUI_ITEM_TYPE.STYLE, styleID) if styleID else None
    if style is not None:
        component = style.getOutfit(first(style.seasons), vehicleCD=vehicleCD).pack()
    else:
        component = CustomizationOutfit()
    component.attachments.extend(getRewardAttachments(rewardID))
    return itemsFactory.createOutfit(component=component, vehicleCD=vehicleCD)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def hasRequiredSerialItem(rewardID, resourceWell=None):
    if not resourceWell.config.getRewardConfig(rewardID).isSerial:
        return True
    else:
        serialItem = getRewardSerialItem(rewardID, resourceWell=resourceWell)
        if serialItem is not None:
            return serialItem.fullCount() > 0
        return False


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getNumberChannelName(rewardID, resourceWell=None):
    return CHANNEL_NAME_PREFIX + resourceWell.getRewardSequence(rewardID)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def fillVehicleCounter(rewardID, vehicleCounterModel, resourceWell=None):
    rewardConfig = resourceWell.config.getRewardConfig(rewardID)
    vehicleCounterModel.setVehicleCount(resourceWell.getRewardLeftCount(rewardID))
    vehicleCounterModel.setIsSerial(rewardConfig.isSerial)
    vehicleCounterModel.setIsVehicleCountAvailable(resourceWell.isRewardCountAvailable(rewardID))


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def fillWellPanelModel(model, rewardID, vehicle=None, resourceWell=None):
    mode = resourceWell.getPurchaseMode()
    isVisible = resourceWell.isActive() and not resourceWell.isForbiddenAccount()
    if mode == PurchaseMode.SEQUENTIAL_PRODUCT:
        isVisible &= not resourceWell.isRewardsOver()
    else:
        isVisible &= resourceWell.isRewardAvailable(rewardID)
    if mode == PurchaseMode.TWO_PARALLEL_PRODUCTS:
        currentRewardID = resourceWell.getCurrentRewardID()
        isVisible &= not currentRewardID or currentRewardID == rewardID
    vehicle = vehicle or resourceWell.getRewardVehicle(rewardID)
    if vehicle is not None:
        fillVehicleInfo(model.vehicleInfo, vehicle)
    model.setIsVisible(isVisible)
    model.setEventMode(convertPurchaseToEventMode(mode))
    for configRewardID, rewardConfig in iteritems(resourceWell.config.rewards):
        if rewardConfig.isSerial:
            model.setTopRewardsCount(rewardConfig.limit)
            model.setProductType(getRewardProductType(configRewardID, resourceWell=resourceWell))
        else:
            model.setRegularRewardsCount(rewardConfig.limit)

    return


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getResourcesLoadingRewardID(rewardID, resourceWell=None):
    if resourceWell.getPurchaseMode() is not PurchaseMode.SEQUENTIAL_PRODUCT:
        return rewardID
    else:
        if resourceWell.isParentRewardAvailable(rewardID):
            return resourceWell.config.getRewardConfig(rewardID).availableAfter
        if resourceWell.isRewardAvailable(rewardID):
            return rewardID
        otherReward = findFirst(lambda item: item[0] != rewardID, resourceWell.config.getSortedRewardsByOrder())
        if otherReward is not None:
            return otherReward[0]
        return 'None'


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def getRewardVehiclesInInventory(resourceWell=None):
    result = []
    for rewardID in resourceWell.config.rewards:
        rewardVehicle = resourceWell.getRewardVehicle(rewardID)
        if rewardVehicle and rewardVehicle.isInInventory:
            result.append(rewardVehicle)

    return result


def getNotificationSettings():
    defaults = AccountSettings.getNotificationDefault(ResourceWell.NOTIFICATIONS)
    return AccountSettings.getNotifications(ResourceWell.NOTIFICATIONS, defaults)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def isNotificationShown(sectionName, resourceWell=None):
    season = resourceWell.config.season
    settings = getNotificationSettings()
    return season in settings.get(sectionName, set())


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def setIsNotificationShown(sectionName, resourceWell=None):
    settings = getNotificationSettings()
    settings[sectionName].add(resourceWell.config.season)
    AccountSettings.setNotifications(ResourceWell.NOTIFICATIONS, settings)


def isStartNotificationShown():
    return isNotificationShown(ResourceWell.START_SHOWN)


def isFinishNotificationShown():
    return isNotificationShown(ResourceWell.END_SHOWN)


def setStartNotificationShown():
    return setIsNotificationShown(ResourceWell.START_SHOWN)


def setFinishNotificationShown():
    return setIsNotificationShown(ResourceWell.END_SHOWN)


def getSettings(settingName, defaultValue=None):
    settings = AccountSettings.getSettings(ResourceWell.SETTINGS)
    return settings.get(settingName, defaultValue)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def setBannerSettings(settingName, resourceWell=None):
    settings = AccountSettings.getSettings(ResourceWell.SETTINGS)
    settings[settingName].add(resourceWell.config.season)
    AccountSettings.setSettings(ResourceWell.SETTINGS, settings)


@dependency.replace_none_kwargs(resourceWell=IResourceWellController)
def isBannerSettingSet(settingName, resourceWell=None):
    season = resourceWell.config.season
    settings = getSettings(settingName, set())
    return season in settings