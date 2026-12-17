from enum import Enum
from frameworks.wulf import ViewModel

class State(Enum):
    NONE = 'none'
    BAN = 'ban'
    PREANNOUNCE = 'preannounce'
    NOVEHICLES = 'noVehicles'
    NOTENOUGHVEHICLES = 'notEnoughVehicles'
    QUALIFICATION = 'qualification'
    CEASEFIREAVAILABLE = 'ceasefireAvailable'
    CEASEFIREUNAVAILABLE = 'ceasefireUnavailable'
    MODEOFFLINE = 'modeOffline'
    SEASONEND = 'seasonEnd'


class BaseEventStateModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(BaseEventStateModel, self).__init__(properties=properties, commands=commands)

    def getState(self):
        return State(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)

    def _initialize(self):
        super(BaseEventStateModel, self)._initialize()
        self._addStringProperty('state')