from __future__ import absolute_import
import typing
from constants import ARENA_PERIOD
from gui.shared.events import DeathCamEvent
if typing.TYPE_CHECKING:
    from typing import Optional
    from gui.battle_control.controllers.kill_cam_ctrl import KillCameraController
    from Vehicle import Vehicle

def isWatchingBattle(period, vehicle, killCamCtrl):
    if period != ARENA_PERIOD.BATTLE or vehicle is None or not vehicle.isAlive():
        return False
    return killCamCtrl is None or killCamCtrl.killCtrlState not in DeathCamEvent.SIMULATION_INCL_FADES