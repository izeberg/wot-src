from __future__ import absolute_import
from cgf_script.registration import registerModule
from RespawnRequestComponent import RespawnRequestComponent

@registerModule
class ClientRespawnsModule(object):
    name = 'ClientRespawnsModule'
    desc = 'Module that registers the respawn request, which marks a policy as belonging to respawn'
    group = 'Battle'
    systems = []
    components = [
     RespawnRequestComponent]