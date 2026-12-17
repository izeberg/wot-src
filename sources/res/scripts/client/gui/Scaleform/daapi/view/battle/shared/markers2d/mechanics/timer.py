from __future__ import absolute_import
import math
from gui.Scaleform.daapi.view.battle.shared.timers_common import PythonTimer
from math_utils import almostZero

class MechanicMarkerTimer(PythonTimer):
    __slots__ = ('__animated', '__statusID', '__vehicleID', '__blinkAnim', '__showCountdown',
                 '__isSourceVehicle')

    def __init__(self, viewObject, vehicleID, typeID, totalTime, currentInterval=1.0, animated=True, statusID=0, blinkAnim=True, showCountdown=True, isSourceVehicle=False):
        super(MechanicMarkerTimer, self).__init__(viewObject, typeID, 0, totalTime, 0, interval=currentInterval)
        self.__animated = animated
        self.__statusID = statusID
        self.__vehicleID = vehicleID
        self.__blinkAnim = blinkAnim
        self.__showCountdown = showCountdown
        self.__isSourceVehicle = isSourceVehicle

    def getStatusID(self):
        return self.__statusID

    def remove(self):
        self.hide()
        self.clear()

    def _showView(self, isBubble=True):
        marker = self._viewObject
        isShown = not almostZero(self.totalTime)
        marker.showMechanicMarkerTimer(self.__vehicleID, self._typeID, self.__statusID, isShown, self.__animated, self.__isSourceVehicle, self.__blinkAnim, self.__showCountdown)

    def _hideView(self):
        marker = self._viewObject
        marker.hideMechanicMarkerTimer(self.__vehicleID, self._typeID, self.__statusID, self.__animated, self.__isSourceVehicle)

    def _updateView(self, showCountdown):
        if self.__showCountdown != showCountdown:
            self.__showCountdown = showCountdown
            self._viewObject.updateMechanicMarkerCountdown(self._typeID, self.__statusID, showCountdown)

    def _setViewSnapshot(self, timeLeft):
        if self.__showCountdown:
            self._viewObject.updateMechanicMarkerTimer(self._typeID, math.ceil(timeLeft), False, self.__statusID)