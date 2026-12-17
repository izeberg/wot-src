from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty
MENACING_GAZE_RADAR_LAYER_KEY = 'menacingGazeRadarLayer'

class MenacingGazeControllerDescriptor(object):
    category = 'Vehicle Mechanics'
    editorTitle = 'Menacing Gaze Controller'
    domain = CGF.Domain.All
    stateController = ComponentProperty(CGF.PropertyType.Link, editorName='State Controller', value=CGF.GameObject)