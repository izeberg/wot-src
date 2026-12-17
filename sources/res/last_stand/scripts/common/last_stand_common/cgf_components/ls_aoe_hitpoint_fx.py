from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty

class LSAoEHitPointFXComponentDescriptor(object):
    category = 'Last Stand'
    editorTitle = 'LS AoE HitPoint FX'
    domain = CGF.Domain.All
    isRadiusBoostProperty = ComponentProperty(type=CGF.PropertyType.Bool, editorName='Is Radius Boost', value=False)