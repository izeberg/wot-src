from __future__ import absolute_import
from fun_random.gui.battle_control.controllers.repository import FunRandomControllerRepository
from hot_n_cold.gui.battle_control.controllers.state_sounds_ctrl import HotNColdStateSoundsController

class HotNColdControllerRepository(FunRandomControllerRepository):
    __slots__ = ()

    @classmethod
    def create(cls, setup):
        repository = super(HotNColdControllerRepository, cls).create(setup)
        repository.addArenaController(HotNColdStateSoundsController(), setup)
        return repository