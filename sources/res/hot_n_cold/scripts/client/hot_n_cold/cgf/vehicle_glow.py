from __future__ import absolute_import
import BigWorld
from hot_n_cold.cgf.glow_blend import GLOW_OFF, blendParams, fadeRatio
from hot_n_cold.cgf.glow_material import findVehicleModel, setGlowShaders, writeGlowParams
_LAND_AT_ONCE_WINDOW = 0.2

class VehicleGlow(object):
    __slots__ = ('_vehicleID', '_start', '_target', '_current', '_fadeStart', '_fadeTime',
                 '_compound', '_model', '_landAtOnceUntil')

    def __init__(self, vehicleID):
        self._vehicleID = vehicleID
        self._start = {}
        self._target = {}
        self._current = {}
        self._fadeStart = 0.0
        self._fadeTime = 0.0
        self._compound = None
        self._model = None
        self._landAtOnceUntil = 0.0
        return

    @property
    def vehicleID(self):
        return self._vehicleID

    @property
    def vehicle(self):
        return BigWorld.entities.get(self._vehicleID)

    def aim(self, target, fadeTime, now):
        self._start = dict(self._current)
        self._target = target
        self._fadeStart = now
        self._fadeTime = 0.0 if now < self._landAtOnceUntil else fadeTime

    def step(self, now):
        if not self._resolve(now):
            return True
        elapsed = now - self._fadeStart
        values = blendParams(self._start, self._target, fadeRatio(elapsed, self._fadeTime))
        changed = {name:value for name, value in values.items() if self._current.get(name) != value}
        if changed:
            writeGlowParams(self._model, changed)
            self._current.update(changed)
        return elapsed < self._fadeTime

    def unlight(self):
        vehicle = self.vehicle
        appearance = getattr(vehicle, 'appearance', None)
        if self._compound is not None and appearance is not None and appearance.compoundModel is self._compound and not appearance.damageState.isCurrentModelDamaged:
            writeGlowParams(self._model, GLOW_OFF)
        self._compound = None
        self._model = None
        self._current = {}
        self._start = {}
        return

    def _resolve(self, now):
        vehicle = self.vehicle
        appearance = getattr(vehicle, 'appearance', None)
        compound = appearance.compoundModel if appearance is not None else None
        if compound is None:
            return False
        else:
            if compound is self._compound:
                return True
            model = findVehicleModel(vehicle)
            if model is None:
                return False
            self._compound = compound
            self._model = model
            self._current = {}
            self._start = {}
            setGlowShaders(vehicle)
            self._landAtOnceUntil = now + _LAND_AT_ONCE_WINDOW
            return True