from __future__ import absolute_import
import abc, logging
from py2to3.patched_future import with_metaclass

class TransitionBase(with_metaclass(abc.ABCMeta, object)):
    _DEV_ONLY = False
    _logger = logging.getLogger('CGFStateMachine')

    @classmethod
    def isDevOnly(cls):
        return cls._DEV_ONLY

    @classmethod
    def transitionTypeName(cls):
        return cls.__name__

    @classmethod
    def transitionDisplayName(cls):
        return cls.__name__

    def activate(self, gameObject):
        pass

    def deactivate(self):
        pass

    @abc.abstractmethod
    def update(self):
        return False

    def debugSuffix(self):
        return ''