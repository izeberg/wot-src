from __future__ import absolute_import

def toLevelChange(previousLevel, stateInfo):
    level = stateInfo['level']
    if level != previousLevel:
        return level
    else:
        return