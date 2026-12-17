from __future__ import absolute_import
import typing
from Event import Event
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.battle_hints.queues import BattleHint

class IBattleHintsOverlapController(object):
    onOverlapChanged = None

    @property
    def isOverlapped(self):
        raise NotImplementedError

    def fini(self):
        raise NotImplementedError

    def hintShown(self, battleHint):
        raise NotImplementedError

    def hintHidden(self):
        raise NotImplementedError