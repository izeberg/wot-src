from __future__ import absolute_import

class PerkContextImplBase(object):

    def __init__(self, perksControllerWeakRef, perkID, perkLevel, scopeID):
        self._perksControllerRef = perksControllerWeakRef
        self._perkLevel = perkLevel
        self.perkID = perkID
        self.scopeID = scopeID
        perksController = self._perksController
        self.vehicleID = perksController.vehicleID if perksController is not None else None
        return

    @property
    def _perksController(self):
        perksController = self._perksControllerRef()
        if perksController is not None and not perksController.isDestroyed:
            return perksController
        else:
            return

    @property
    def vehicle(self):
        raise NotImplementedError

    @property
    def perkLevel(self):
        raise NotImplementedError

    @perkLevel.setter
    def perkLevel(self, value):
        raise NotImplementedError

    def addFactorModifier(self, factor, value):
        raise NotImplementedError

    def removeFactorModifiers(self, factor, numMods):
        raise NotImplementedError

    def dropAllPerkModifiers(self):
        raise NotImplementedError

    def notifyOnClient(self, *_):
        raise NotImplementedError

    def notifyOnClientRibbon(self, *_):
        raise NotImplementedError