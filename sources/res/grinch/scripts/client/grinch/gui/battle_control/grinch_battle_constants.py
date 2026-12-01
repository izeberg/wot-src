from __future__ import absolute_import
from gui.battle_control import battle_constants
from constants_utils import ConstInjector

class VEHICLE_VIEW_STATE(battle_constants.VEHICLE_VIEW_STATE, ConstInjector):
    SONAR = 618970019642690137449562112
    DART_STUN = 1237940039285380274899124224
    HEALING_INTERRUPTED = 2475880078570760549798248448
    BEING_CHASED_BY_MISSILE = 4951760157141521099596496896