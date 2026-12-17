from __future__ import absolute_import
from constants import ARENA_PERIOD
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.gui.scaleform.daapi.view.battle.hint_panel import plugins
from gui.Scaleform.daapi.view.battle.shared.hint_panel.component import BattleHintPanel

class LSBattleHintPanel(BattleHintPanel):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(LSBattleHintPanel, self).__init__()
        self.__confirmed = False
        self.__isEnabled = False

    def setPeriod(self, period):
        super(LSBattleHintPanel, self).setPeriod(period)
        if period == ARENA_PERIOD.BATTLE and not self.__isEnabled:
            self._onPrebattleEnter()

    def _populate(self):
        super(LSBattleHintPanel, self)._populate()
        prebattleCtrl = self.__sessionProvider.dynamic.prebattleSetup
        if prebattleCtrl is not None:
            prebattleCtrl.onSelectionConfirmed += self._onSelectionConfirmed
            prebattleCtrl.onBattleStarted += self._onSelectionConfirmed
        return

    def _dispose(self):
        prebattleCtrl = self.__sessionProvider.dynamic.prebattleSetup
        if prebattleCtrl is not None:
            prebattleCtrl.onSelectionConfirmed -= self._onSelectionConfirmed
            prebattleCtrl.onBattleStarted -= self._onSelectionConfirmed
        super(LSBattleHintPanel, self)._dispose()
        return

    def _onSelectionConfirmed(self):
        self.__confirmed = True
        self._onPrebattleEnter()

    def _isVehicleConfirmed(self):
        prebattleCtrl = self.__sessionProvider.dynamic.prebattleSetup
        return prebattleCtrl and prebattleCtrl.isSelectionConfirmed() or self.__confirmed

    def _setIsBattleLoaded(self, value):
        self.__isEnabled = bool(value and self._isVehicleConfirmed())
        super(LSBattleHintPanel, self)._setIsBattleLoaded(self.__isEnabled)

    def _createPlugins(self):
        commonPlugins = super(LSBattleHintPanel, self)._createPlugins()
        return plugins.updatePlugins(commonPlugins)