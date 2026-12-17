from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty

class BaseRuleComponentDescriptor(object):
    category = 'RuleGating'
    domain = CGF.Domain.All
    inverted = ComponentProperty(type=CGF.PropertyType.Bool, editorName='inverted', value=False)