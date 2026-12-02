from __future__ import absolute_import
from gui.shared.tooltips.contexts import HangarContext
from holiday_ops.gui.server_events import recruit_helper

class HONotRecruitedTankmanContext(HangarContext):

    def buildItem(self, recruitID):
        return recruit_helper.getHORecruitInfo(recruitID)