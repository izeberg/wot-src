from enum import Enum
from frameworks.wulf import ViewModel

class ChallengeViewTabs(Enum):
    TOURNAMENT = 'tournament'
    TOURNAMENTCOMPLETED = 'tournamentCompleted'
    GUESTA = 'guestA'
    HEADQUARTERS = 'headquarters'
    SACKOWNER = 'sackOwner'


class GladeViewTabs(Enum):
    TOWN = 'Town'
    FIR = 'Fir'
    FAIR = 'Fair'
    INSTALLATION = 'Installation'
    RESOURCES = 'Resources'


class FriendGladeViewTabs(Enum):
    TOWN = 'FriendTown'
    FIR = 'FriendFir'
    FAIR = 'FriendFair'
    INSTALLATION = 'FriendInstallation'
    RESOURCES = 'FriendResources'


class HoTabs(ViewModel):
    __slots__ = ()

    def __init__(self, properties=0, commands=0):
        super(HoTabs, self).__init__(properties=properties, commands=commands)

    def _initialize(self):
        super(HoTabs, self)._initialize()