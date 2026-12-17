from __future__ import absolute_import
from events_containers.common.containers import ClientEventsContainer

class _ReplayEvents(ClientEventsContainer):

    @property
    def isPlaying(self):
        return self.__isPlaying

    @property
    def isRecording(self):
        return self.__isRecording

    @property
    def isTimeWarp(self):
        return self.__isTimeWarp

    @property
    def isLastWarpRewind(self):
        return self.__isLastWarpRewind

    def __init__(self):
        super(_ReplayEvents, self).__init__()
        self.onTimeWarpStart = self._createEvent()
        self.onTimeWarpFinish = self._createEvent()
        self.onPause = self._createEvent()
        self.onMuteSound = self._createEvent()
        self.onPlaybackSpeedChanged = self._createEvent()
        self.onWatcherNotify = self._createEvent()
        self.onReplayTerminated = self._createEvent()
        self.__isPlaying = False
        self.__isRecording = False
        self.__isTimeWarp = False
        self.__isLastWarpRewind = False

    def onRecording(self):
        self.__isRecording = True

    def onPlaying(self):
        self.__isPlaying = True

    def callOnTimeWarpStart(self, isRewind):
        self.__isTimeWarp = True
        self.__isLastWarpRewind = isRewind
        self.onTimeWarpStart()

    def callOnTimeWarpFinish(self):
        self.onTimeWarpFinish()
        self.__isTimeWarp = False


g_replayEvents = _ReplayEvents()