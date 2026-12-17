from enum import Enum
from frameworks.wulf import ViewModel

class KillCamState(Enum):
    NONE = 'none'
    INACTIVE = 'inactive'
    PREPARING = 'preparing'
    STARTING = 'starting'
    ACTIVE = 'active'
    PAUSE = 'pause'
    RESUME = 'resume'
    ENDING = 'ending'
    FINISHED = 'finished'


class SpectatorMode(Enum):
    NONE = 'none'
    FOLLOW = 'follow'
    FREECAM = 'freeCam'


class CameraStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(CameraStateModel, self).__init__(properties=properties, commands=commands)

    def getCtrlMode(self):
        return self._getString(0)

    def setCtrlMode(self, value):
        self._setString(0, value)

    def getKillCamState(self):
        return KillCamState(self._getString(1))

    def setKillCamState(self, value):
        self._setString(1, value.value)

    def getIsSimplifiedKillCam(self):
        return self._getBool(2)

    def setIsSimplifiedKillCam(self, value):
        self._setBool(2, value)

    def getSpectatorMode(self):
        return SpectatorMode(self._getString(3))

    def setSpectatorMode(self, value):
        self._setString(3, value.value)

    def _initialize(self):
        super(CameraStateModel, self)._initialize()
        self._addStringProperty('ctrlMode', '')
        self._addStringProperty('killCamState', KillCamState.NONE.value)
        self._addBoolProperty('isSimplifiedKillCam', False)
        self._addStringProperty('spectatorMode', SpectatorMode.NONE.value)