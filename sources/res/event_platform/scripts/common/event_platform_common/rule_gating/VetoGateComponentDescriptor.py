from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty

class VetoGateComponentDescriptor(object):
    category = 'RuleGating'
    editorTitle = 'VetoGateComponent'
    domain = CGF.Domain.All
    vetoes = ComponentProperty(type=CGF.PropertyType.StringList, editorName='vetoes', value=[])
    vetoCount = ComponentProperty(type=CGF.PropertyType.Int, editorName='vetoCount', value=0)