from __future__ import absolute_import
import CGF, Triggers
from cgf_script.registration import ComponentProperty, registerComponent

@registerComponent
class GrinchHealingBaseComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchHealingBaseComponent'
    domain = CGF.Domain.All
    trigger = ComponentProperty(type=CGF.PropertyType.Link, editorName='AreaTrigger', value=Triggers.AreaTriggerComponent)

    def __init__(self):
        self.enterReactionID = None
        self.exitReactionID = None
        return


@registerComponent
class IsAtHealBaseComponent(object):
    category = 'Grinch'
    editorTitle = 'IsAtHealBaseComponent'
    domain = CGF.Domain.All