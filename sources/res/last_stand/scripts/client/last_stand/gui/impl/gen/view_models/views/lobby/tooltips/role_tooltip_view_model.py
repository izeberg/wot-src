from frameworks.wulf import ViewModel

class RoleTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(RoleTooltipViewModel, self).__init__(properties=properties, commands=commands)

    def getRoleKey(self):
        return self._getString(0)

    def setRoleKey(self, value):
        self._setString(0, value)

    def _initialize(self):
        super(RoleTooltipViewModel, self)._initialize()
        self._addStringProperty('roleKey', '')