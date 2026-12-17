from frameworks.wulf import Array, ViewModel
from battle_modifiers.gui.impl.gen.view_models.views.lobby.feature.modifier_model import ModifierModel

class ModifiersGroupModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ModifiersGroupModel, self).__init__(properties=properties, commands=commands)

    def getTitle(self):
        return self._getString(0)

    def setTitle(self, value):
        self._setString(0, value)

    def getModifiers(self):
        return self._getArray(1)

    def setModifiers(self, value):
        self._setArray(1, value)

    @staticmethod
    def getModifiersType():
        return ModifierModel

    def _initialize(self):
        super(ModifiersGroupModel, self)._initialize()
        self._addStringProperty('title', '')
        self._addArrayProperty('modifiers', Array())