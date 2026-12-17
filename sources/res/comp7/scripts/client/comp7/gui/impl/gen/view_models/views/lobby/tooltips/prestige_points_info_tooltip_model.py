from frameworks.wulf import Map, ViewModel

class PrestigePointsInfoTooltipModel(ViewModel):
    __slots__ = ()
    CAUSING_DAMAGE = 'causingDamage'
    RECON_ASSIST = 'reconAssist'
    BATTLE_ASSIST = 'battleAssist'
    SUPPORT = 'support'
    TACTICAL_ACTIVITY = 'tacticalActivity'

    def __init__(self, properties=1, commands=0):
        super(PrestigePointsInfoTooltipModel, self).__init__(properties=properties, commands=commands)

    def getPrestigePoints(self):
        return self._getMap(0)

    def setPrestigePoints(self, value):
        self._setMap(0, value)

    @staticmethod
    def getPrestigePointsType():
        return (unicode, int)

    def _initialize(self):
        super(PrestigePointsInfoTooltipModel, self)._initialize()
        self._addMapProperty('prestigePoints', Map(unicode, int))