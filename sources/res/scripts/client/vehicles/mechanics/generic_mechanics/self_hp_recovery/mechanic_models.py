from __future__ import absolute_import, division
import typing, BigWorld
from constants import PHASED_MECHANIC_STATE
from gui.battle_control.components_states.ammo import DefaultComponentAmmoState
from gui.battle_control.battle_constants import CANT_SHOOT_ERROR
from gui.shared.utils.decorators import ReprInjector
from vehicles.mechanics.generic_mechanics.self_hp_recovery import ISelfHPRecoveryMechanicState

class SelfHPRecoveryAmmoState(DefaultComponentAmmoState):

    def __init__(self, mechanicState, canShoot):
        super(SelfHPRecoveryAmmoState, self).__init__()
        self.__mechanicState = mechanicState
        self.__canShoot = canShoot

    def canShootValidation(self):
        if self.__mechanicState.isActive and not self.__canShoot:
            return (False, CANT_SHOOT_ERROR.SELF_HP_RECOVERY_BLOCKING)
        return super(SelfHPRecoveryAmmoState, self).canShootValidation()


@ReprInjector.simple('state', 'usesLeft', 'timeLeft', 'progress', 'isAvailable', 'isActive', 'interruptReason')
class SelfHPRecoveryMechanicState(ISelfHPRecoveryMechanicState):

    def __init__(self, state, usageCount, baseTime, endTime, interruptReason):
        self.__state = state
        self.__baseTime = baseTime
        self.__endTime = endTime
        self.__usesLeft = usageCount
        self.__interruptReason = interruptReason

    @classmethod
    def fromComponentStatus(cls, status):
        return cls(status.state, status.usageCount, status.baseTime, status.endTime, status.interruptReason)

    @property
    def state(self):
        return self.__state

    @property
    def usesLeft(self):
        return self.__usesLeft

    @property
    def interruptReason(self):
        return self.__interruptReason

    @property
    def timeLeft(self):
        return max(0.0, self.__endTime - BigWorld.serverTime() if self.__endTime > 0 else self.__baseTime)

    @property
    def progress(self):
        return max(0.0, 1.0 - self.timeLeft / self.__baseTime if self.__baseTime > 0 else 1.0)

    @property
    def isAvailable(self):
        return self.__state == PHASED_MECHANIC_STATE.READY

    @property
    def isActive(self):
        return self.__state == PHASED_MECHANIC_STATE.ACTIVE

    def isTransition(self, other):
        return self.state != other.state