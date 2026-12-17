from __future__ import absolute_import
import CGF
from cgf_script.registration import registerModule
from event_platform.rule_gating.policy_lookup_system import PolicyLookupSystem
from DeathTimerRuleComponent import DeathTimerRuleComponent
from DisconnectionRuleComponent import DisconnectionRuleComponent
from PolicyEntityLinkComponent import PolicyEntityLinkComponent
from VehicleAliveRuleComponent import VehicleAliveRuleComponent
from VetoGateComponent import VetoGateComponent

@registerModule
class ClientRuleGatingModule(object):
    name = 'ClientRuleGatingModule'
    desc = 'Module that exposes replicated policies to the client and finds them per entity and consumer'
    group = 'Battle'
    systems = [
     CGF.RegisterSystem(PolicyLookupSystem, domain=CGF.Domain.Client)]
    components = [
     PolicyEntityLinkComponent,
     VetoGateComponent,
     VehicleAliveRuleComponent,
     DeathTimerRuleComponent,
     DisconnectionRuleComponent]