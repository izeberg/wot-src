from __future__ import absolute_import
import typing
from itertools import chain
from events_containers.common.containers import ClientEventsContainer

class _ChannelsSharedEvents(ClientEventsContainer):

    def __init__(self):
        super(_ChannelsSharedEvents, self).__init__()
        self.onChannelInited = self._createEvent()
        self.onPlayerEnterChannelByAction = self._createEvent()
        self.onChannelDestroyed = self._createEvent()
        self.onConnectingToSecureChannel = self._createEvent()
        self.onChannelInfoUpdated = self._createEvent()
        self.onConnectStateChanged = self._createEvent()
        self.onMessageReceived = self._createEvent()
        self.onHistoryReceived = self._createEvent()
        self.onCommandReceived = self._createEvent()


class ChannelEvents(ClientEventsContainer):

    def __init__(self):
        super(ChannelEvents, self).__init__()
        self.onConnectStateChanged = self._createEvent()
        self.onChannelInfoUpdated = self._createEvent()
        self.onMembersListChanged = self._createEvent()
        self.onMemberStatusChanged = self._createEvent()


class MemberEvents(ClientEventsContainer):

    def __init__(self):
        super(MemberEvents, self).__init__()
        self.onMemberStatusChanged = self._createEvent()


class _VOIPSharedEvents(ClientEventsContainer):

    def __init__(self):
        super(_VOIPSharedEvents, self).__init__()
        self.onCredentialReceived = self._createEvent()
        self.onCredentialFailed = self._createEvent()
        self.onChannelAvailable = self._createEvent()
        self.onChannelLost = self._createEvent()
        self.onChannelEntered = self._createEvent()
        self.onChannelLeft = self._createEvent()
        self.onVoiceChatInitSucceeded = self._createEvent()
        self.onVoiceChatInitFailed = self._createEvent()
        self.onPlayerSpeaking = self._createEvent()
        self.onCaptureDeviceSetFailed = self._createEvent()


class _UsersSharedEvents(ClientEventsContainer):

    def __init__(self):
        super(_UsersSharedEvents, self).__init__()
        self.onFriendsReceived = self._createEvent()
        self.onIgnoredReceived = self._createEvent()
        self.onMutedReceived = self._createEvent()
        self.onUsersListReceived = self._createEvent()
        self.onUserActionReceived = self._createEvent()
        self.onBattleUserActionReceived = self._createEvent()
        self.onEmptyGroupsChanged = self._createEvent()
        self.onUserStatusUpdated = self._createEvent()
        self.onClanMembersListChanged = self._createEvent()
        self.onFindUsersComplete = self._createEvent()
        self.onFindUsersFailed = self._createEvent()
        self.onFriendshipRequestsAdded = self._createEvent()
        self.onFriendshipRequestsUpdated = self._createEvent()
        self.onNotesListReceived = self._createEvent()


class _ServiceChannelEvents(ClientEventsContainer):

    def __init__(self):
        super(_ServiceChannelEvents, self).__init__()
        self.onServerMessageReceived = self._createEvent()
        self.onCustomMessageDataReceived = self._createEvent()
        self.onClientMessageReceived = self._createEvent()
        self.onChatMessageReceived = self._createEvent()


class _ShadowEvents(ClientEventsContainer):

    def __init__(self):
        super(_ShadowEvents, self).__init__()
        self.onActionDone = self._createEvent()
        self.onActionFailed = self._createEvent()


class _MessengerEvents(ClientEventsContainer):

    def __init__(self):
        super(_MessengerEvents, self).__init__()
        self.__channels = _ChannelsSharedEvents()
        self.__users = _UsersSharedEvents()
        self.__serviceChannel = _ServiceChannelEvents()
        self.__voip = _VOIPSharedEvents()
        self.__shadow = _ShadowEvents()
        self.onErrorReceived = self._createEvent()
        self.onCustomMessage = self._createEvent()
        self.onPluginConnected = self._createEvent()
        self.onPluginDisconnected = self._createEvent()
        self.onPluginConnectFailed = self._createEvent()
        self.onLockPopUpMessages = self._createEvent()
        self.onUnlockPopUpMessages = self._createEvent()

    @property
    def channels(self):
        return self.__channels

    @property
    def users(self):
        return self.__users

    @property
    def serviceChannel(self):
        return self.__serviceChannel

    @property
    def voip(self):
        return self.__voip

    @property
    def shadow(self):
        return self.__shadow

    @property
    def listeners(self):
        return chain.from_iterable((
         super(_MessengerEvents, self).listeners,
         self.__channels.listeners, self.__users.listeners, self.__serviceChannel.listeners,
         self.__voip.listeners, self.__shadow.listeners))

    @property
    def hasListeners(self):
        return super(_MessengerEvents, self).hasListeners or self.__channels.hasListeners or self.__users.hasListeners or self.__serviceChannel.hasListeners or self.__voip.hasListeners or self.__shadow.hasListeners

    def clear(self):
        super(_MessengerEvents, self).clear()
        self.__channels.clear()
        self.__users.clear()
        self.__serviceChannel.clear()
        self.__voip.clear()
        self.__shadow.clear()


g_messengerEvents = _MessengerEvents()