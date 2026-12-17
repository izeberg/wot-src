from frameworks.wulf import ViewModel

class MainPluginsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(MainPluginsModel, self).__init__(properties=properties, commands=commands)

    def getVignettePluginPath(self):
        return self._getString(0)

    def setVignettePluginPath(self, value):
        self._setString(0, value)

    def _initialize(self):
        super(MainPluginsModel, self)._initialize()
        self._addStringProperty('vignettePluginPath', '')