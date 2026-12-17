from __future__ import absolute_import
import logging, typing
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdater
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.consumables.ammo_ctrl import AmmoController, _GunSettings
_logger = logging.getLogger(__name__)

class CurrentShellUpdater(ViewUpdater):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, view):
        super(CurrentShellUpdater, self).__init__(view)
        self.__lastPushed = None
        return

    def initialize(self):
        super(CurrentShellUpdater, self).initialize()
        ammoCtrl = self.__sessionProvider.shared.ammo
        if ammoCtrl is None:
            _logger.error('No AmmoController found.')
            return
        else:
            ammoCtrl.onCurrentShellChanged += self.__onCurrentShellChanged
            ammoCtrl.onCurrentShellReset += self.__onCurrentShellChanged
            ammoCtrl.onGunSettingsSet += self.__onCurrentShellChanged
            ammoCtrl.onShellsUpdated += self.__onCurrentShellChanged
            ammoCtrl.onShellsAdded += self.__onCurrentShellChanged
            ammoCtrl.onShellsCleared += self.__onCurrentShellChanged
            self.__onCurrentShellChanged()
            return

    def finalize(self):
        ammoCtrl = self.__sessionProvider.shared.ammo
        if ammoCtrl is not None:
            ammoCtrl.onCurrentShellChanged -= self.__onCurrentShellChanged
            ammoCtrl.onCurrentShellReset -= self.__onCurrentShellChanged
            ammoCtrl.onGunSettingsSet -= self.__onCurrentShellChanged
            ammoCtrl.onShellsUpdated -= self.__onCurrentShellChanged
            ammoCtrl.onShellsAdded -= self.__onCurrentShellChanged
            ammoCtrl.onShellsCleared -= self.__onCurrentShellChanged
        self.__lastPushed = None
        super(CurrentShellUpdater, self).finalize()
        return

    def __onCurrentShellChanged(self, *_):
        ammoCtrl = self.__sessionProvider.shared.ammo
        if ammoCtrl is None:
            return
        else:
            gunSettings = ammoCtrl.getGunSettings()
            shellCD, shellQuantity = self.__getCurrentShell(ammoCtrl)
            newShellState = (shellCD, shellQuantity, gunSettings)
            if newShellState == self.__lastPushed:
                return
            self.__lastPushed = newShellState
            self.view.onCurrentShellChanged(shellCD, shellQuantity, gunSettings)
            return

    @staticmethod
    def __getCurrentShell(ammoCtrl):
        currentShellCD = ammoCtrl.getCurrentShellCD()
        if currentShellCD is None:
            return (None, 0)
        else:
            quantity, _ = ammoCtrl.getShells(currentShellCD)
            return (currentShellCD, quantity)