from __future__ import absolute_import
import CGF, GenericComponents
from cgf_client_common.entity_dyn_components import ReplicableDynamicScriptComponent
from cgf_script.registration import registerReplicableComponent
from last_stand_common.cgf_components.ls_aoe_hitpoint_fx import LSAoEHitPointFXComponentDescriptor
_DEFAULT_LAYER = 'default'
_BOOST_LAYER = 'boost'

@registerReplicableComponent
class LSAoEHitPointFXComponent(ReplicableDynamicScriptComponent, LSAoEHitPointFXComponentDescriptor):
    pass


class LSAoEHitPointFXSystem(CGF.System):
    ReplicableAdded = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRw(LSAoEHitPointFXComponent))
    Reactions = CGF.Reactions(ReplicableAdded)

    def update(self):
        for gameObject, comp in self.reaction(self.ReplicableAdded):
            self.__onReplicationDone(gameObject, comp.isRadiusBoost)

    def __onReplicationDone(self, gameObject, isRadiusBoost):
        if not gameObject.valid:
            return
        animator = gameObject.findWrite(GenericComponents.AnimatorComponent)
        if animator:
            layerName = _BOOST_LAYER if isRadiusBoost else _DEFAULT_LAYER
            animator.startLayerByName(layerName, 0.0)