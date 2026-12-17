from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class RolePassivePanelMeta(BaseDAAPIComponent):

    def as_setDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setData(data)

    def as_setActiveS(self, idx, isActive):
        if self._isDAAPIInited():
            return self.flashObject.as_setActive(idx, isActive)