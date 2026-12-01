from __future__ import absolute_import
from gui.impl.lobby.lootbox_system.base.submodels.single_box_rewards import SingleBoxRewards as BaseSingleBoxRewards
from holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers import getHolidayOpsLootBoxesBonusPacker
from holiday_ops.gui.impl.lobby.lootbox_system.decorators import createHOTooltipContentDecorator

class SingleBoxRewards(BaseSingleBoxRewards):

    def _getBonusPacker(self):
        return getHolidayOpsLootBoxesBonusPacker(self.__eventName)

    @createHOTooltipContentDecorator()
    def createToolTipContent(self, event, contentID):
        return super(SingleBoxRewards, self).createToolTipContent(event, contentID)