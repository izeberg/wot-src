from __future__ import absolute_import
from typing import TYPE_CHECKING
import CGF
from PolicyEntityLinkComponent import PolicyEntityLinkComponent
if TYPE_CHECKING:
    from typing import Optional, Type

class PolicyLookupSystem(CGF.System):
    PolicyIterate = CGF.IterateReaction(CGF.GameObject, CGF.Ro(PolicyEntityLinkComponent))
    Reactions = CGF.Reactions(PolicyIterate)

    def update(self):
        pass

    def findPolicy(self, entityId, requestType):
        for policyGO, link in self.reaction(self.PolicyIterate):
            if link.entityId == entityId and policyGO.findRead(requestType) is not None:
                return policyGO

        return