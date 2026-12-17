from __future__ import absolute_import
import CGF, CgfStateMachine
from cgf_script.registration import registerModule
from HotNColdBattleStateComponent import HotNColdBattleStateComponent
from hot_n_cold.cgf.attachment_system import HotNColdAttachmentSystem
from hot_n_cold.cgf.glow_system import HotNColdGlowSystem
from hot_n_cold.cgf.state_mirror_system import HotNColdStateMirrorSystem
from hot_n_cold_common.cgf_components import CustomEmissionComponent

@registerModule
class HotNColdClientModule(object):
    name = 'Hot & Cold Client Module'
    desc = 'Client side of the Hot & Cold state machine and the tank state glow'
    group = 'Hot & Cold'
    systems = [
     CGF.RegisterSystem(HotNColdStateMirrorSystem, domain=CGF.Domain.Client, updateBefore=(
      CgfStateMachine.StateMachineSystem,)),
     CGF.RegisterSystem(HotNColdAttachmentSystem, domain=CGF.Domain.Client),
     CGF.RegisterSystem(HotNColdGlowSystem, domain=CGF.Domain.Client)]
    components = [
     HotNColdBattleStateComponent,
     CustomEmissionComponent]