from __future__ import absolute_import
from typing import TYPE_CHECKING
import CGF
from event_platform.rule_gating.policy_lookup_system import PolicyLookupSystem
if TYPE_CHECKING:
    from typing import Any, Optional, Type

def getPolicyComponent(spaceID, entityId, requestType, componentType):
    system = CGF.getSystem(spaceID, PolicyLookupSystem)
    if system is None:
        return
    else:
        policyGO = system.findPolicy(entityId, requestType)
        if policyGO is not None:
            return policyGO.findRead(componentType)
        return