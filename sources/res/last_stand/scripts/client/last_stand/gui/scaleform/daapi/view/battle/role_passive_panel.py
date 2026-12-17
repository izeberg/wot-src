from __future__ import absolute_import
from future.utils import viewitems
import BattleReplay
from PlayerEvents import g_playerEvents
from constants import ARENA_PERIOD
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
from last_stand.gui.ls_gui_constants import BATTLE_CTRL_ID
from last_stand.gui.role_passives.providers import RolePassiveState
from last_stand.gui.scaleform.daapi.view.meta.RolePassivePanelMeta import RolePassivePanelMeta
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, Optional

class LSRolePassivePanel(RolePassivePanelMeta):
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self):
        super(LSRolePassivePanel, self).__init__()
        self.__groupToIdx = {}

    @property
    def controller(self):
        return self.sessionProvider.dynamic.getControllerByID(BATTLE_CTRL_ID.LS_ROLE_PASSIVES_CTRL)

    def _populate(self):
        super(LSRolePassivePanel, self)._populate()
        ctrl = self.controller
        if ctrl is None or not ctrl.isRolePassivesEnabled():
            return
        ctrl.onPassiveStatusChanged += self.__onPassiveStatusChanged
        ctrl.onPassivesInvalidated += self.__onPassivesInvalidated
        g_playerEvents.onArenaPeriodChange += self.__onArenaPeriodChange
        self.__rebuild()
        return

    def _dispose(self):
        ctrl = self.controller
        if ctrl is not None:
            ctrl.onPassiveStatusChanged -= self.__onPassiveStatusChanged
            ctrl.onPassivesInvalidated -= self.__onPassivesInvalidated
        g_playerEvents.onArenaPeriodChange -= self.__onArenaPeriodChange
        self.__groupToIdx = {}
        super(LSRolePassivePanel, self)._dispose()
        return

    def __onPassiveStatusChanged(self, vehicle, group):
        if group not in self.__groupToIdx:
            return
        else:
            ctrl = self.controller
            if ctrl is None:
                return
            arenaPeriod = self.sessionProvider.shared.arenaPeriod.getPeriod()
            self.as_setActiveS(self.__groupToIdx[group], self.__isPassiveActive(ctrl, group, arenaPeriod))
            return

    def __onPassivesInvalidated(self):
        self.__rebuild()

    def __onArenaPeriodChange(self, period, periodEndTime, periodLength, periodAdditionalInfo):
        ctrl = self.controller
        if ctrl is None:
            return
        else:
            arenaPeriod = self.sessionProvider.shared.arenaPeriod.getPeriod()
            for group, idx in viewitems(self.__groupToIdx):
                self.as_setActiveS(idx, self.__isPassiveActive(ctrl, group, arenaPeriod))

            return

    def __rebuild(self):
        ctrl = self.controller
        if ctrl is None:
            return
        else:
            views = ctrl.getPlayerPassiveViews()
            self.__groupToIdx = {view['group']:idx for idx, view in enumerate(views)}
            arenaPeriod = self.sessionProvider.shared.arenaPeriod.getPeriod()
            self.as_setDataS([ self.__makeVO(ctrl, view, arenaPeriod) for view in views ])
            return

    def __makeVO(self, ctrl, view, arenaPeriod):
        return {'abilityIcon': view['icon'], 
           'roleIcon': view['roleIcon'], 
           'tooltip': ctrl.makeTooltipText(view['tooltip']), 
           'isActive': self.__isPassiveActive(ctrl, view['group'], arenaPeriod)}

    def __isPassiveActive(self, ctrl, group, arenaPeriod):
        if arenaPeriod >= ARENA_PERIOD.BATTLE or BattleReplay.isPlaying():
            return ctrl.getPlayerPassiveStatus(group) == RolePassiveState.ACTIVE
        return False