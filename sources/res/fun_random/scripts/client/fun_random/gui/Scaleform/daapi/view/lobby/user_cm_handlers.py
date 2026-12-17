from __future__ import absolute_import
import typing
from constants import PREBATTLE_TYPE
from gui.Scaleform.daapi.view.lobby.lobby_constants import USER
from shared_utils import findFirst
if typing.TYPE_CHECKING:
    from gui.Scaleform.daapi.view.lobby.user_cm_handlers import BaseUserCMHandler, UserContextMenuInfo

def disableInviteFromFullFunSquad(handler, options, userCMInfo):
    inviteItem = findFirst(lambda item: item['id'] == USER.INVITE, options)
    if inviteItem is not None and handler.isSquadAlreadyCreated(PREBATTLE_TYPE.FUN_RANDOM) and not handler.platoonCtrl.hasFreeSlot():
        inviteItem['initData']['enabled'] = False
    return options