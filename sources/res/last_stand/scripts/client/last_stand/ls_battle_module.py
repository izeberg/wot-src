from __future__ import absolute_import
import CGF
from constants import IS_CLIENT
from cgf_script.registration import registerModule
from LSAoEHitPointFXComponent import LSAoEHitPointFXComponent
if IS_CLIENT:
    from LSAoEHitPointFXComponent import LSAoEHitPointFXSystem
else:

    class LSAoEHitPointFXSystem(object):
        Reactions = CGF.Reactions()


@registerModule
class LSBattleClientModule(object):
    name = 'Last Stand Battle Client Module'
    desc = 'Last Stand client-side battle CGF components'
    group = 'Last Stand'
    systems = [
     CGF.RegisterSystem(LSAoEHitPointFXSystem, domain=CGF.Domain.Client)]
    components = [
     LSAoEHitPointFXComponent]