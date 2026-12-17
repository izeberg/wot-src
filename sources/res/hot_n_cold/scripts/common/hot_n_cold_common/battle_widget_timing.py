from __future__ import absolute_import
from math_common import round_py2_style_int
from hot_n_cold_constants import COLD_LEVEL

def toWidgetTiming(stateInfo, serverNow, clientNow):
    level = stateInfo['level']
    enterTime = stateInfo['enterTime']
    endTime = stateInfo['endTime']
    if level == COLD_LEVEL or endTime <= enterTime:
        return (level, 0, 0)
    startTimeMs = round_py2_style_int((enterTime - serverNow + clientNow) * 1000)
    durationMs = round_py2_style_int((endTime - enterTime) * 1000)
    return (level, startTimeMs, durationMs)