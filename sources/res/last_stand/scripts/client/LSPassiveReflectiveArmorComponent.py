from __future__ import absolute_import
import functools, logging
from collections import OrderedDict
import BigWorld, CGF, GenericComponents, Math
from aih_constants import CTRL_MODE_NAME
from BeamRibbonComponent import BeamRibbonComponent
from CGF import HierarchyComponent
from dyn_components_groups import groupComponent
from helpers import isPlayerAvatar
from helpers.CallbackDelayer import CallbacksSetByID
from xml_config_specs import BoolParam, FloatParam, IntParam
from script_component.DynamicScriptComponent import DynamicScriptComponent
from ls_dyn_object_cache import LSPrefabs, getPrefabPath
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Dict, List, Optional, Set
_logger = logging.getLogger(__name__)
_BEAM_PREFAB = LSPrefabs.BEAM_REFLECTIVE_ARMOR
_SNIPER_MODES = (CTRL_MODE_NAME.SNIPER, CTRL_MODE_NAME.DUAL_GUN, CTRL_MODE_NAME.TWIN_GUN)

@groupComponent(anchorAtAttacker=BoolParam(default=True), hideInSniperMode=BoolParam(default=True), minBeamDistance=FloatParam(default=0.0), beamYOffset=FloatParam(default=2.0), loadTimeout=FloatParam(default=5.0), maxActiveBeams=IntParam(default=8))
class LSPassiveReflectiveArmorComponent(DynamicScriptComponent):

    def __init__(self):
        super(LSPassiveReflectiveArmorComponent, self).__init__()
        self._beams = OrderedDict()
        self._targets = {}
        self._loading = set()
        self._callbacks = CallbacksSetByID()
        self._isReady = False

    def onDestroy(self):
        self._removeAllBeams()
        self._callbacks.clear()
        self._loading.clear()
        if self._isReady:
            self._isReady = False
            self.__unsubscribe()
        super(LSPassiveReflectiveArmorComponent, self).onDestroy()

    def showReflectionImpulse(self, attackerID, attackerPosition):
        if attackerID in self._loading or attackerID in self._beams:
            return
        if self._isSuppressed(attackerID, attackerPosition):
            return
        else:
            prefabPath = getPrefabPath(_BEAM_PREFAB)
            if not prefabPath:
                _logger.error('[LS_REFLECT_BEAM] no prefab registered for %s', _BEAM_PREFAB)
                return
            anchorAtAttacker = self._anchorAtAttacker
            ownFallback = self._raised(self.entity.position)
            attackerFallback = self._raised(attackerPosition)
            sourcePosition = attackerFallback if anchorAtAttacker else ownFallback
            targetPosition = ownFallback if anchorAtAttacker else attackerFallback
            sourceGO = self._entityGameObject(self._sourceEntity(attackerID))
            self._enforceBeamLimit()
            self._loading.add(attackerID)
            self._callbacks.delayCallback(attackerID, self._loadTimeout, self._onLoadTimeout, attackerID)
            onLoaded = functools.partial(self._onBeamLoaded, attackerID, targetPosition, sourceGO is None)
            if sourceGO is not None:
                CGF.loadAndCreatePrefabWithParent(prefabPath, sourceGO, self._localOffset(), onLoaded)
            else:
                CGF.loadAndCreatePrefab(prefabPath, self.spaceID, sourcePosition, onLoaded)
            return

    @property
    def _anchorAtAttacker(self):
        return self.groupComponentConfig.anchorAtAttacker

    @property
    def _hideInSniperMode(self):
        return self.groupComponentConfig.hideInSniperMode

    @property
    def _minBeamDistance(self):
        return self.groupComponentConfig.minBeamDistance

    @property
    def _beamYOffset(self):
        return self.groupComponentConfig.beamYOffset

    @property
    def _loadTimeout(self):
        return self.groupComponentConfig.loadTimeout

    @property
    def _maxActiveBeams(self):
        return self.groupComponentConfig.maxActiveBeams

    def _isSuppressed(self, attackerID, attackerPosition):
        if self._isTooClose(attackerID, attackerPosition):
            return True
        if not self._isReady or not self._hideInSniperMode:
            return False
        return BigWorld.player().inputHandler.ctrlModeName in _SNIPER_MODES

    def _isTooClose(self, attackerID, fallbackPosition):
        minDistance = self._minBeamDistance
        if minDistance <= 0.0:
            return False
        else:
            attacker = BigWorld.entity(attackerID)
            attackerPosition = fallbackPosition if attacker is None or attacker.isDestroyed else attacker.position
            return self.entity.position.distTo(attackerPosition) < minDistance

    def _sourceEntity(self, attackerID):
        if self._anchorAtAttacker:
            return BigWorld.entity(attackerID)
        return self.entity

    def _targetEntity(self, attackerID):
        if self._anchorAtAttacker:
            return self.entity
        return BigWorld.entity(attackerID)

    def _onAvatarReady(self):
        super(LSPassiveReflectiveArmorComponent, self)._onAvatarReady()
        self._isReady = True
        player = BigWorld.player()
        player.onVehicleLeaveWorld += self._onVehicleLeaveWorld
        if self._hideInSniperMode:
            player.inputHandler.onCameraChanged += self.__onCameraChanged

    def _onVehicleLeaveWorld(self, vehicle):
        vehicleID = vehicle.id
        if vehicleID == self.entity.id:
            self._dropAllBeams()
        elif vehicleID in self._beams or vehicleID in self._loading:
            self._loading.discard(vehicleID)
            self._removeBeam(vehicleID)

    def _raised(self, position):
        raised = Math.Vector3(position)
        raised.y += self._beamYOffset
        return raised

    def _localOffset(self):
        return Math.Vector3(0.0, self._beamYOffset, 0.0)

    @staticmethod
    def _safeRemove(queue, gameObject):
        if gameObject is not None and gameObject.valid:
            queue.removeGameObject(gameObject)
        return

    @staticmethod
    def _entityGameObject(entity):
        if entity is None or entity.isDestroyed:
            return
        gameObject = getattr(entity, 'entityGameObject', None)
        if gameObject is None:
            appearance = getattr(entity, 'appearance', None)
            gameObject = getattr(appearance, 'gameObject', None) if appearance is not None else None
        if gameObject is not None and gameObject.valid:
            return gameObject
        else:
            return

    def _createTarget(self, queue, parentGO, fallbackPosition):
        target = queue.createGameObject()
        if parentGO is not None:
            queue.createComponent(target, HierarchyComponent, parentGO)
            queue.createComponent(target, CGF.TransformComponent, self._localOffset())
            queue.createComponent(target, GenericComponents.NodeFollowerComponent, '', parentGO.uuid)
        else:
            queue.createComponent(target, CGF.TransformComponent, fallbackPosition)
        return target

    def _bindRoot(self, queue, root, parentGO):
        if parentGO is None:
            return
        else:
            hierarchy = queue.component(root, HierarchyComponent)
            transform = queue.component(root, CGF.TransformComponent)
            if hierarchy is None or transform is None:
                return
            hierarchy.parent = parentGO.uuid
            transform.position = self._localOffset()
            return

    def _onLoadTimeout(self, attackerID):
        self._loading.discard(attackerID)

    def _onBeamLoaded(self, attackerID, targetPosition, isSourceDetached, objects, queue):
        if attackerID not in self._loading:
            return False
        else:
            self._loading.discard(attackerID)
            root = objects[0]
            beam = queue.component(root, BeamRibbonComponent)
            if beam is None:
                _logger.error('[LS_REFLECT_BEAM] prefab has no BeamRibbonComponent, attackerID=%s', attackerID)
                return False
            if isSourceDetached:
                self._bindRoot(queue, root, self._entityGameObject(self._sourceEntity(attackerID)))
            target = self._createTarget(queue, self._entityGameObject(self._targetEntity(attackerID)), targetPosition)
            beam.target = target.uuid
            self._targets[attackerID] = target
            self._beams[attackerID] = queue.gameObject(root)
            self._callbacks.delayCallback(attackerID, beam.lifetime, self._removeBeam, attackerID)
            return True

    def _enforceBeamLimit(self):
        while self._beams and len(self._beams) + len(self._loading) >= self._maxActiveBeams:
            self._removeBeam(list(self._beams)[0])

    def _commandQueue(self):
        if self.entity.isDestroyed:
            return None
        else:
            return CGF.CommandQueue(self.spaceID)

    def _removeBeam(self, attackerID):
        self._callbacks.stopCallback(attackerID)
        beam = self._beams.pop(attackerID, None)
        target = self._targets.pop(attackerID, None)
        queue = self._commandQueue()
        if queue is not None:
            self._safeRemove(queue, beam)
            self._safeRemove(queue, target)
        return

    def _removeAllBeams(self):
        queue = self._commandQueue()
        if queue is not None:
            for gameObject in self._beams.values():
                self._safeRemove(queue, gameObject)

            for gameObject in self._targets.values():
                self._safeRemove(queue, gameObject)

        self._beams.clear()
        self._targets.clear()
        return

    def _dropAllBeams(self):
        for attackerID in list(self._loading) + list(self._beams):
            self._callbacks.stopCallback(attackerID)

        self._loading.clear()
        self._removeAllBeams()

    def __unsubscribe(self):
        player = BigWorld.player() if isPlayerAvatar() else None
        if player is None:
            return
        else:
            if player.onVehicleLeaveWorld is not None:
                player.onVehicleLeaveWorld -= self._onVehicleLeaveWorld
            if not self._hideInSniperMode:
                return
            inputHandler = player.inputHandler
            if inputHandler is not None and inputHandler.onCameraChanged is not None:
                inputHandler.onCameraChanged -= self.__onCameraChanged
            return

    def __onCameraChanged(self, mode, currentVehicleId=None):
        if mode in _SNIPER_MODES:
            self._dropAllBeams()