from __future__ import absolute_import
import typing
from gui.Scaleform.daapi.view.battle.shared.markers2d.mechanics.player.menacing_gaze_marker_plugin import MenacingGazePlayerMarkerPlugin
from gui.Scaleform.daapi.view.battle.shared.markers2d.plugins import MarkerPluginCollection
from gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater import IVehicleTrackedMechanicsView, VehicleTrackedMechanicsUpdater
from gui.veh_mechanics.battle.updaters.updaters_common import ViewUpdatersCollection
from items.vehicle_mechanics_types import VehicleMechanicKeys
if typing.TYPE_CHECKING:
    from typing import Dict, Type
    from items.vehicle_mechanics_types import VehicleMechanicKey
    from gui.Scaleform.daapi.view.battle.shared.markers2d.mechanics.player.player_mechanic_plugin import VehicleMechanicPlayerMarkerPlugin

class VehicleMechanicsMarkerPluginCollection(MarkerPluginCollection, IVehicleTrackedMechanicsView):
    _VEHICLE_MECHANIC_PLUGINS_MAP = {VehicleMechanicKeys.MENACING_GAZE: MenacingGazePlayerMarkerPlugin}

    def __init__(self, parentObj):
        super(VehicleMechanicsMarkerPluginCollection, self).__init__(parentObj)
        self.__updatersCollection = None
        self.__trackedMechanics = None
        return

    def init(self):
        super(VehicleMechanicsMarkerPluginCollection, self).init()
        self.__updatersCollection = ViewUpdatersCollection()
        self.__trackedMechanics = set()

    def start(self):
        super(VehicleMechanicsMarkerPluginCollection, self).start()
        self.__updatersCollection.initialize([VehicleTrackedMechanicsUpdater(self)])

    def stop(self):
        self.__updatersCollection.finalize()
        self.__removeTrackedMechanics(self.__trackedMechanics)
        self.__trackedMechanics.clear()
        super(VehicleMechanicsMarkerPluginCollection, self).stop()

    def fini(self):
        self.__updatersCollection.destroy()
        super(VehicleMechanicsMarkerPluginCollection, self).fini()

    def onTrackedMechanicsUpdate(self, mechanics):
        newMechanics = set(mechanics)
        self.__removeTrackedMechanics(self.__trackedMechanics - newMechanics)
        self.__addTrackedMechanics(newMechanics - self.__trackedMechanics)
        self.__trackedMechanics = newMechanics

    def __addTrackedMechanics(self, mechanics):
        self.addPlugins({mechanic.uniqueName:self._VEHICLE_MECHANIC_PLUGINS_MAP[mechanic] for mechanic in mechanics if mechanic in self._VEHICLE_MECHANIC_PLUGINS_MAP}, autoStart=True)

    def __removeTrackedMechanics(self, mechanics):
        self.removePlugins(*[ mechanic.uniqueName for mechanic in mechanics ])