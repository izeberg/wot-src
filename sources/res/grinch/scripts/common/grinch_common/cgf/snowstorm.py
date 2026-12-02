from __future__ import absolute_import
import CGF, Triggers
from cgf_script.registration import registerComponent, ComponentProperty

@registerComponent
class GrinchSnowstormTriggerComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchSnowstormTriggerComponent'
    domain = CGF.Domain.All
    trigger = ComponentProperty(type=CGF.PropertyType.Link, editorName='AreaTrigger', value=Triggers.AreaTriggerComponent)

    def __init__(self):
        self.enterReactionId = None
        self.exitReactionId = None
        return


@registerComponent
class GrinchSnowstormTarget(object):
    category = 'Grinch'
    editorTitle = 'GrinchSnowstormTarget'
    domain = CGF.Domain.All