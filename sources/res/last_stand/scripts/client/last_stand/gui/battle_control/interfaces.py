from __future__ import absolute_import
from gui.battle_control.arena_info.interfaces import IArenaLoadController
from gui.battle_control.controllers.interfaces import IBattleController
from last_stand.gui.role_passives.contract import ILSRolePassivesData

class ILSRolePassivesBattleController(IBattleController, ILSRolePassivesData):
    __slots__ = ()
    onPassiveStatusChanged = None
    onPassivesInvalidated = None

    def getPlayerPassiveViews(self):
        raise NotImplementedError

    def getPlayerPassiveView(self, group):
        raise NotImplementedError

    def getPlayerPassiveStatus(self, group):
        raise NotImplementedError

    def makeTooltipText(self, tooltipData):
        raise NotImplementedError


class ILSVOIPController(IArenaLoadController):
    __slots__ = ()

    @property
    def isVoipSupported(self):
        raise NotImplementedError

    @property
    def isVoipEnabled(self):
        raise NotImplementedError

    @property
    def isTeamChannelAvailable(self):
        raise NotImplementedError

    @property
    def isJoined(self):
        raise NotImplementedError

    @property
    def isTeamVoipEnabled(self):
        raise NotImplementedError

    def toggleChannelConnection(self):
        raise NotImplementedError