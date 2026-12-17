from enum import Enum
from frameworks.wulf import ViewModel

class State(Enum):
    PRE_BATTLE = 'preBattle'
    NOT_READY = 'notReady'
    READY = 'ready'
    COOLDOWN = 'cooldown'
    DISABLED = 'disabled'
    DEPLOYING = 'deploying'


class AbilityWidgetState(ViewModel):
    __slots__ = ()

    def __init__(self, properties=0, commands=0):
        super(AbilityWidgetState, self).__init__(properties=properties, commands=commands)

    def _initialize(self):
        super(AbilityWidgetState, self)._initialize()