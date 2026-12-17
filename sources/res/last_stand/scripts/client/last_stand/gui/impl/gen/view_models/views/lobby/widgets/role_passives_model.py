from frameworks.wulf import Array, ViewModel
from last_stand.gui.impl.gen.view_models.views.lobby.widgets.role_passive_model import RolePassiveModel

class RolePassivesModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(RolePassivesModel, self).__init__(properties=properties, commands=commands)

    def getRolePassives(self):
        return self._getArray(0)

    def setRolePassives(self, value):
        self._setArray(0, value)

    @staticmethod
    def getRolePassivesType():
        return RolePassiveModel

    def _initialize(self):
        super(RolePassivesModel, self)._initialize()
        self._addArrayProperty('rolePassives', Array())