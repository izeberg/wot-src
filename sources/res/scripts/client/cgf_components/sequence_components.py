from __future__ import absolute_import
import CGF
from cgf_script.registration import registerComponent

@registerComponent
class SequenceSnapshotComponent(object):
    editorTitle = 'Sequence Snapshot'
    domain = CGF.Domain.Client


@registerComponent
class SequencePauseComponent(object):
    editorTitle = 'Sequence Pause'
    domain = CGF.Domain.Client