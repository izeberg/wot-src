from __future__ import absolute_import
from gui.battle_results.reusable.shared import VehicleDetailedInfo, VehicleSummarizeInfo, no_key_error
from constants import DEATH_REASON_ALIVE

class Comp7CoreVehicleDetailedInfo(VehicleDetailedInfo):
    __slots__ = ('_prestigePoints', '_roleSkillUsed', '_healthRepair', '_alliedHealthRepair',
                 '_entityCaptured', '_prestigePointsCausingDamage', '_prestigePointsReconAssist',
                 '_prestigePointsBattleAssist', '_prestigePointsSupport', '_prestigePointsTacticalActivity')

    def __init__(self, vehicleID, vehicle, player, deathReason=DEATH_REASON_ALIVE):
        super(Comp7CoreVehicleDetailedInfo, self).__init__(vehicleID, vehicle, player, deathReason)
        self._prestigePoints = 0
        self._roleSkillUsed = 0
        self._healthRepair = 0
        self._alliedHealthRepair = 0
        self._entityCaptured = {}
        self._prestigePointsCausingDamage = 0
        self._prestigePointsReconAssist = 0
        self._prestigePointsBattleAssist = 0
        self._prestigePointsSupport = 0
        self._prestigePointsTacticalActivity = 0

    @property
    def prestigePoints(self):
        return self._prestigePoints

    @property
    def roleSkillUsed(self):
        return self._roleSkillUsed

    @property
    def healthRepair(self):
        return self._healthRepair

    @property
    def alliedHealthRepair(self):
        return self._alliedHealthRepair

    @property
    def entityCaptured(self):
        return self._entityCaptured

    @property
    def prestigePointsCausingDamage(self):
        return self._prestigePointsCausingDamage

    @property
    def prestigePointsReconAssist(self):
        return self._prestigePointsReconAssist

    @property
    def prestigePointsBattleAssist(self):
        return self._prestigePointsBattleAssist

    @property
    def prestigePointsSupport(self):
        return self._prestigePointsSupport

    @property
    def prestigePointsTacticalActivity(self):
        return self._prestigePointsTacticalActivity

    @classmethod
    @no_key_error
    def makeForVehicle(cls, vehicleID, vehicle, player, vehicleRecords, critsRecords=None):
        info = super(Comp7CoreVehicleDetailedInfo, cls).makeForVehicle(vehicleID, vehicle, player, vehicleRecords, critsRecords)
        info._prestigePoints = vehicleRecords.get('comp7PrestigePoints', 0)
        info._roleSkillUsed = vehicleRecords.get('roleSkillUsed', 0)
        info._healthRepair = vehicleRecords.get('healthRepair', 0)
        info._alliedHealthRepair = vehicleRecords.get('alliedHealthRepair', 0)
        info._entityCaptured = vehicleRecords.get('entityCaptured', {})
        info._prestigePointsCausingDamage = vehicleRecords.get('comp7PrestigePointsCausingDamage', 0)
        info._prestigePointsReconAssist = vehicleRecords.get('comp7PrestigePointsReconAssist', 0)
        info._prestigePointsBattleAssist = vehicleRecords.get('comp7PrestigePointsBattleAssist', 0)
        info._prestigePointsSupport = vehicleRecords.get('comp7PrestigePointsSupport', 0)
        info._prestigePointsTacticalActivity = vehicleRecords.get('comp7PrestigePointsTacticalActivity', 0)
        return info


class Comp7CoreVehicleSummarizeInfo(VehicleSummarizeInfo):

    @property
    def prestigePoints(self):
        return self._accumulate('prestigePoints')

    @property
    def roleSkillUsed(self):
        return self._accumulate('roleSkillUsed')

    @property
    def healthRepair(self):
        return self._accumulate('healthRepair')

    @property
    def alliedHealthRepair(self):
        return self._accumulate('alliedHealthRepair')

    @property
    def entityCaptured(self):
        return self._collectToDict('entityCaptured')

    @property
    def prestigePointsCausingDamage(self):
        return self._accumulate('prestigePointsCausingDamage')

    @property
    def prestigePointsReconAssist(self):
        return self._accumulate('prestigePointsReconAssist')

    @property
    def prestigePointsBattleAssist(self):
        return self._accumulate('prestigePointsBattleAssist')

    @property
    def prestigePointsSupport(self):
        return self._accumulate('prestigePointsSupport')

    @property
    def prestigePointsTacticalActivity(self):
        return self._accumulate('prestigePointsTacticalActivity')