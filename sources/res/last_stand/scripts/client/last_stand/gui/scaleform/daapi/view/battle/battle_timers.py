from __future__ import absolute_import
import BigWorld
from helpers import dependency
from gui.Scaleform.daapi.view.battle.shared import battle_timers
from gui.battle_control.battle_constants import COUNTDOWN_STATE
from gui.impl import backport
from gui.impl.gen import R
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.skeletons.ls_controller import ILSController
from constants import ARENA_PERIOD
_HIDE_ALL_DELAY = 1.0

class PreBattleTimer(battle_timers.PreBattleTimer):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)
    __lsCtrl = dependency.descriptor(ILSController)

    def __init__(self):
        super(PreBattleTimer, self).__init__()
        self._hideAllCB = None
        self._arenaBonusType = None
        self.__arenaPeriod = None
        self.__isVehicleSelectionConfirmed = False
        return

    @property
    def prebattleCtrl(self):
        return self.__sessionProvider.dynamic.prebattleSetup

    @property
    def isVehicleSelectionConfirmed(self):
        return self.__isVehicleSelectionConfirmed or self.prebattleCtrl is not None and self.prebattleCtrl.isSelectionConfirmed()

    def _populate(self):
        super(PreBattleTimer, self)._populate()
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.onSelectionConfirmed += self._onPrebattleVehicleSelectionConfirmed
        return

    def _dispose(self):
        self._clearHideAllCB()
        if self.prebattleCtrl is not None:
            self.prebattleCtrl.onSelectionConfirmed -= self._onPrebattleVehicleSelectionConfirmed
        super(PreBattleTimer, self)._dispose()
        return

    def _isVehicleSwitchingEnabled(self):
        return self.__lsCtrl.getModeSettings().isPrebattleVehicleSwitchEnabled

    def updateBattleCtx(self, battleCtx):
        self._arenaBonusType = battleCtx.getArenaDP().getPersonalDescription().getArenaBonusType()
        self.as_setMessageS(self._getMessage())
        self.as_setWinConditionTextS(self._getWinMessage())

    def _onPrebattleVehicleSelectionConfirmed(self):
        self.__isVehicleSelectionConfirmed = True
        self.as_setMessageS(self._getDifficultyMessage())
        messageId = R.strings.last_stand_battle.prebattle.description.message()
        self.as_setWinConditionTextS(backport.text(messageId))

    def _getMessage(self):
        if self._state == COUNTDOWN_STATE.WAIT:
            return backport.text(R.strings.last_stand_battle.prebattle.waiting.title())
        if self._isVehicleSwitchingEnabled() and not self.isVehicleSelectionConfirmed:
            return backport.text(R.strings.last_stand_battle.prebattle.vehicleSelection.title())
        return self._getDifficultyMessage()

    def _getDifficultyMessage(self):
        difficulty = backport.text(R.strings.last_stand_battle.prebattle.difficulty.num(self._arenaBonusType)())
        return backport.text(R.strings.last_stand_battle.prebattle.description.title(), difficulty=difficulty)

    def _getWinConditionText(self, battleCtx):
        return self._getWinMessage()

    def _getWinMessage(self):
        if not self._isVehicleSwitchingEnabled() or self.isVehicleSelectionConfirmed:
            messageId = R.strings.last_stand_battle.prebattle.description.message()
        elif self._isVehicleSwitchingEnabled() and self.__arenaPeriod == ARENA_PERIOD.WAITING:
            messageId = R.strings.last_stand_battle.prebattle.waiting.additionalInfo()
        else:
            return ''
        return backport.text(messageId)

    def _onHideAll(self, speed):
        self._clearHideAllCB()
        self._hideAllCB = BigWorld.callback(_HIDE_ALL_DELAY, self._doHideAll)

    def _doHideAll(self):
        self._clearHideAllCB()
        self.as_hideAllS(False)

    def _clearHideAllCB(self):
        if self._hideAllCB is not None:
            BigWorld.cancelCallback(self._hideAllCB)
            self._hideAllCB = None
        return

    def setPeriod(self, period):
        self.__arenaPeriod = period
        self.as_setWinConditionTextS(self._getWinMessage())
        super(PreBattleTimer, self).setPeriod(period)