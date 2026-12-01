from __future__ import absolute_import
from future.utils import lmap
from typing import Optional, List, Dict, Union
from holiday_ops_common.settings import ResourceCollectingConsts

class ResourceCollectingConfig(object):

    def __init__(self, config):
        self._config = config

    def getCollectingDescriptors(self):
        return lmap(CollectingDescriptor, self._config.get(ResourceCollectingConsts.COLLECTINGS) or [])

    def getCollectingDescriptorByIndex(self, idx):
        collections = self._config.get(ResourceCollectingConsts.COLLECTINGS)
        if collections and 0 <= idx < len(collections):
            return CollectingDescriptor(collections[idx])
        else:
            return

    def getNextCollectingDescriptor(self, activeIndex):
        collections = self._config.get(ResourceCollectingConsts.COLLECTINGS)
        if not collections:
            return
        else:
            if activeIndex is None:
                return CollectingDescriptor(collections[0])
            return CollectingDescriptor(collections[(activeIndex + 1 if len(collections) > activeIndex + 1 else 0)])

    def getFriendResources(self):
        return self._config.get(ResourceCollectingConsts.FRIEND_RESOURCES, {})

    def getCollectingNotifyTimeout(self):
        return self._config.get(ResourceCollectingConsts.NOTIFY_TIMEOUT, 0)

    def getNoFriendsNotifyTimeout(self):
        return self._config.get(ResourceCollectingConsts.NOTIFY_NO_FRIENDS_TIMEOUT, 0)


class CollectingDescriptor(object):

    def __init__(self, config):
        self._config = config

    def getID(self):
        return self._config.get(ResourceCollectingConsts.COLLECTING_ID)

    @staticmethod
    def getSkippedDaysAmount(lastCollectingDay, currentDay):
        dayDelta = currentDay - lastCollectingDay
        if dayDelta < 0:
            return dayDelta
        if dayDelta > 0:
            return dayDelta - 1
        return 0

    def getResources(self, skippedDays):
        resourcesCollecting = self._config.get(ResourceCollectingConsts.RESOURCES_COLLECTING, [])
        if skippedDays < 0 or not resourcesCollecting:
            return {}
        return resourcesCollecting[(skippedDays if skippedDays < len(resourcesCollecting) else -1)]

    def getCollectingCooldown(self):
        return self._config.get(ResourceCollectingConsts.COOLDOWN, None)