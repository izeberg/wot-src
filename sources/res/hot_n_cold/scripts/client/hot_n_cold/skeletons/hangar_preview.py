from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class IHotNColdHangarPreview(IGameController):

    @property
    def look(self):
        raise NotImplementedError