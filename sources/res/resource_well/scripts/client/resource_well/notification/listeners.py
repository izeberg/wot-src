from __future__ import absolute_import
import logging
from typing import Optional
from gui import SystemMessages
from gui.SystemMessages import SM_TYPE
from gui.impl import backport
from gui.impl.gen import R
from gui.shared.formatters import text_styles
from gui.shared.notifications import NotificationPriorityLevel
from helpers import dependency
from notification.listeners import _NotificationListener
from resource_well.gui.feature.constants import PurchaseMode
from resource_well.gui.feature.resource_well_helpers import isStartNotificationShown, isFinishNotificationShown, setStartNotificationShown, setFinishNotificationShown, getRewardProductType
from resource_well.gui.impl.gen.view_models.views.lobby.enums import ProductType
from resource_well.notification.decorators import ResourceWellStartDecorator
from shared_utils import first
from skeletons.gui.resource_well import IResourceWellController
_logger = logging.getLogger(__name__)

class ResourceWellListener(_NotificationListener):
    __RESOURCE_WELL_MESSAGES = R.strings.messenger.serviceChannelMessages.resourceWell
    __START_ENTITY_ID = 0
    __resourceWell = dependency.descriptor(IResourceWellController)

    def __init__(self):
        self.__prevIsEnabled = None
        self.__prevIsFinished = None
        super(ResourceWellListener, self).__init__()
        return

    def start(self, model):
        result = super(ResourceWellListener, self).start(model)
        if result:
            self.__resourceWell.onEventUpdated += self.__onEventStateUpdated
            self.__resourceWell.onSettingsChanged += self.__onEventStateUpdated
            self.__tryNotify()
        return result

    def stop(self):
        self.__resourceWell.onEventUpdated -= self.__onEventStateUpdated
        self.__resourceWell.onSettingsChanged -= self.__onEventStateUpdated
        super(ResourceWellListener, self).stop()

    def __onEventStateUpdated(self):
        self.__tryNotify()

    def __tryNotify(self):
        self.__checkPause()
        if not isStartNotificationShown() and self.__resourceWell.isActive():
            self.__pushStarted()
            return
        else:
            if self.__prevIsFinished is None:
                self.__prevIsFinished = self.__resourceWell.isFinished()
                return
            isFinished = self.__resourceWell.isFinished()
            if not isFinishNotificationShown() and self.__prevIsFinished != isFinished:
                self.__prevIsFinished = isFinished
                if isFinished:
                    self.__pushFinished()
                return
            return

    def __checkPause(self):
        if not self.__resourceWell.isStarted() or self.__resourceWell.isFinished():
            self.__prevIsEnabled = None
            return
        else:
            if self.__prevIsEnabled is None and self.__resourceWell.isStarted() and not self.__resourceWell.isFinished():
                self.__prevIsEnabled = self.__resourceWell.isEnabled()
                return
            isEnabled = self.__resourceWell.isEnabled()
            if self.__prevIsEnabled is not isEnabled:
                self.__prevIsEnabled = isEnabled
                if isEnabled:
                    self.__pushEnabled()
                else:
                    self.__pushPaused()
            return

    def __pushPaused(self):
        text = backport.text(R.strings.messenger.serviceChannelMessages.resourceWell.pause.text())
        SystemMessages.pushMessage(text=text, type=SM_TYPE.ErrorSimple, priority=NotificationPriorityLevel.HIGH)

    def __pushEnabled(self):
        text = backport.text(R.strings.messenger.serviceChannelMessages.resourceWell.enabled.text())
        SystemMessages.pushMessage(text=text, type=SM_TYPE.Warning, priority=NotificationPriorityLevel.HIGH)

    def __pushStarted(self):
        model = self._model()
        if model is not None:
            if self.__resourceWell.getPurchaseMode() in (
             PurchaseMode.SEQUENTIAL_PRODUCT, PurchaseMode.ONE_SERIAL_PRODUCT):
                text = self.__getSingleVehicleText()
            else:
                text = self.__getTwoVehiclesText()
            title = backport.text(R.strings.messenger.serviceChannelMessages.resourceWell.start.title())
            messageData = {'title': title, 'text': text}
            model.addNotification(ResourceWellStartDecorator(message=messageData, entityID=self.__START_ENTITY_ID, model=model))
            setStartNotificationShown()
        return

    def __getSingleVehicleText(self):
        rewardID = first(self.__resourceWell.config.rewards)
        vehicle = self.__resourceWell.getRewardVehicle(rewardID)
        vehicleName = text_styles.crystal(vehicle.shortUserName if vehicle is not None else '')
        if self.__hasAttachmentProduct():
            textResID = self.__RESOURCE_WELL_MESSAGES.oneVehicleAttachmentStart.text()
        else:
            textResID = self.__RESOURCE_WELL_MESSAGES.oneVehicleStart.text()
        return backport.text(textResID, vehicle=vehicleName)

    def __hasAttachmentProduct(self):
        return any(getRewardProductType(rewardID, resourceWell=self.__resourceWell) is ProductType.ATTACHMENT for rewardID in self.__resourceWell.config.rewards)

    def __getTwoVehiclesText(self):
        rewardIDs = list(self.__resourceWell.config.rewards)
        if len(rewardIDs) != 2:
            _logger.error('At parallel launch must be two vehicles, got %s', rewardIDs)
            return
        else:
            vehicles = [ self.__resourceWell.getRewardVehicle(rewardID) for rewardID in rewardIDs ]
            vehicleNames = [ text_styles.crystal(vehicle.shortUserName if vehicle is not None else '') for vehicle in vehicles ]
            return backport.text(R.strings.messenger.serviceChannelMessages.resourceWell.twoVehiclesStart.text(), firstVehicle=vehicleNames[0], secondVehicle=vehicleNames[1])

    def __pushFinished(self):
        SystemMessages.pushMessage(text=backport.text(R.strings.messenger.serviceChannelMessages.resourceWell.end.text()), type=SM_TYPE.ResourceWellEnd, messageData={'title': backport.text(R.strings.messenger.serviceChannelMessages.resourceWell.end.title())})
        setFinishNotificationShown()