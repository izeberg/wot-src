from __future__ import absolute_import
from events_containers.common.containers import ContainersListener
from gui.Scaleform.daapi.view.battle.shared.markers2d.plugins import MarkersUpdatersPlugin

class VehicleMechanicPlayerMarkerPlugin(MarkersUpdatersPlugin, ContainersListener):

    def stop(self):
        self._clearState()
        super(VehicleMechanicPlayerMarkerPlugin, self).stop()

    def _clearState(self):
        pass