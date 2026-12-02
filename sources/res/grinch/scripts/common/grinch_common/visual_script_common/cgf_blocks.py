from __future__ import absolute_import
from visual_script import ASPECT
from visual_script.block import Block
from visual_script.cgf_blocks import CGFMeta
from visual_script.dependency import dependencyImporter
from visual_script.slot_types import SLOT_TYPE
CGF, GenericComponents = dependencyImporter('CGF', 'GenericComponents')

class GrinchAttachPosition(Block, CGFMeta):

    def __init__(self, *args, **kwargs):
        super(GrinchAttachPosition, self).__init__(*args, **kwargs)
        self._in = self._makeEventInputSlot('in', self._execute)
        self._go = self._makeDataInputSlot('go', SLOT_TYPE.GAME_OBJECT)
        self._target = self._makeDataInputSlot('target', SLOT_TYPE.GAME_OBJECT)
        self._out = self._makeEventOutputSlot('out')

    def _execute(self):
        go = self._go.getValue()
        target = self._target.getValue()
        queue = CGF.CommandQueue(go.spaceID)
        queue.createComponent(go, GenericComponents.PositionConstraintComponent, target.uuid)
        self._out.call()

    @classmethod
    def blockCategory(cls):
        return 'Grinch'

    @classmethod
    def blockAspects(cls):
        return [ASPECT.SERVER, ASPECT.CLIENT]