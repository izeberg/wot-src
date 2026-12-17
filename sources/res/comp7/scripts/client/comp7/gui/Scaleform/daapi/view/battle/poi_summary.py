from __future__ import absolute_import
import typing, BigWorld
from future.utils import viewitems
from gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants import POI_TYPE_UI_MAPPING
from helpers import dependency
from points_of_interest.mixins import PointsOfInterestListener
from points_of_interest_shared import ENEMY_VEHICLE_ID
from skeletons.gui.battle_session import IBattleSessionProvider
if typing.TYPE_CHECKING:
    from points_of_interest.components import PoiStateComponent

class Comp7PoiSummaryController(PointsOfInterestListener):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def __init__(self, onUpdate):
        super(Comp7PoiSummaryController, self).__init__()
        self.__onUpdate = onUpdate
        self.__mapPoiTypes = {}
        self.__lastData = None
        return

    def startControl(self):
        self._registerPoiListener()
        poiCtrl = self.__sessionProvider.dynamic.pointsOfInterest
        if poiCtrl is not None:
            poiCtrl.onCapturedPointsChanged += self.__update
        return

    def stopControl(self):
        self._unregisterPoiListener()
        poiCtrl = self.__sessionProvider.dynamic.pointsOfInterest
        if poiCtrl is not None:
            poiCtrl.onCapturedPointsChanged -= self.__update
        self.__mapPoiTypes.clear()
        self.__onUpdate = None
        return

    def onPoiAdded(self, poiState):
        self.__mapPoiTypes[poiState.id] = POI_TYPE_UI_MAPPING[poiState.type]
        self.__update()

    def onPoiRemoved(self, poiState):
        self.__mapPoiTypes.pop(poiState.id, None)
        self.__update()
        return

    def __update(self):
        if self.__onUpdate is None:
            return
        else:
            data = self.__buildData()
            if data != self.__lastData:
                self.__lastData = data
                self.__onUpdate(data)
            return

    @staticmethod
    def __getCapturedPoints():
        teamInfo = getattr(BigWorld.player().arena, 'teamInfo', None)
        poiTeamInfo = getattr(teamInfo, 'PoiTeamInfoComponent', None)
        if poiTeamInfo is not None:
            return poiTeamInfo.capturedPoints
        else:
            return {}

    def __buildData(self):
        allies = {}
        enemies = {}
        for vehicleID, poiIDs in viewitems(self.__getCapturedPoints()):
            target = enemies if vehicleID == ENEMY_VEHICLE_ID else allies
            for poiID in poiIDs:
                poiType = self.__mapPoiTypes.get(poiID)
                if poiType is not None:
                    target[poiType] = target.get(poiType, 0) + 1

        types = sorted(set(self.__mapPoiTypes.values()))
        return {'allies': [ {'type': poiType, 'count': allies.get(poiType, 0)} for poiType in types ], 'enemies': [ {'type': poiType, 'count': enemies.get(poiType, 0)} for poiType in types ]}