from __future__ import absolute_import
import typing
from vehicles.mechanics.mechanic_states import IMechanicState

class ISelfHPRecoveryMechanicState(IMechanicState):

    @classmethod
    def fromComponentStatus(cls, status):
        raise NotImplementedError

    @property
    def state(self):
        raise NotImplementedError

    @property
    def usesLeft(self):
        raise NotImplementedError

    @property
    def interruptReason(self):
        raise NotImplementedError

    @property
    def timeLeft(self):
        raise NotImplementedError

    @property
    def progress(self):
        raise NotImplementedError

    @property
    def isAvailable(self):
        raise NotImplementedError

    @property
    def isActive(self):
        raise NotImplementedError

    def isTransition(self, other):
        raise NotImplementedError