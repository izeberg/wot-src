from gui.Scaleform.daapi.view.battle.shared.consumables_panel import ConsumablesPanel

class ConsumablesPanelMeta(ConsumablesPanel):

    def as_addAbilitySlotS(self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText):
        if self._isDAAPIInited():
            return self.flashObject.as_addAbilitySlot(idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText)

    def as_updateAbilityS(self, idx, stage, count, timeRemaining, maxTime):
        if self._isDAAPIInited():
            return self.flashObject.as_updateAbility(idx, stage, count, timeRemaining, maxTime)

    def as_updateAbilityCostS(self, idx, cost):
        if self._isDAAPIInited():
            return self.flashObject.as_updateAbilityCost(idx, cost)

    def as_addPassiveAbilitySlotS(self, idx, iconPath, state, tooltipText):
        if self._isDAAPIInited():
            return self.flashObject.as_addPassiveAbilitySlot(idx, iconPath, state, tooltipText)

    def as_updatePassiveAbilityS(self, idx, iconPath, state, tooltipText):
        if self._isDAAPIInited():
            return self.flashObject.as_updatePassiveAbility(idx, iconPath, state, tooltipText)

    def as_resetPassiveAbilitiesS(self, slots=None):
        if self._isDAAPIInited():
            return self.flashObject.as_resetPassiveAbilities(slots)

    def as_setPreparedS(self, idx):
        if self._isDAAPIInited():
            return self.flashObject.as_setPrepared(idx)

    def as_setAbilitiesIncompleteS(self, isIncomplete):
        if self._isDAAPIInited():
            return self.flashObject.as_setAbilitiesIncomplete(isIncomplete)

    def as_setShellsPanelEnabledS(self, enabled):
        if self._isDAAPIInited():
            return self.flashObject.as_setShellsPanelEnabled(enabled)