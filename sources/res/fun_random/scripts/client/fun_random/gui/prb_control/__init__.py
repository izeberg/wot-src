from __future__ import absolute_import
from constants import PREBATTLE_TYPE, QUEUE_TYPE
from fun_random_common.fun_constants import ARENA_BONUS_TYPE
from fun_random.gui.battle_results.fun_stats_controller import FunBattleResultStatsCtrl
from fun_random.gui.feature.util.fun_mixins import FunAssetPacksMixin
from fun_random.gui.fun_gui_constants import FUNCTIONAL_FLAG
from fun_random.gui.impl.lobby.tooltips.fun_random_progression_tooltip_view import FunRandomProgressionTooltipView
from fun_random.gui.prb_control.formatters.invites import FunPrbInviteHtmlTextFormatter
from fun_random.gui.prb_control.storages.fun_random_storage import FunRandomStorage
from fun_random.gui.Scaleform.daapi.view.lobby.user_cm_handlers import disableInviteFromFullFunSquad
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.mode_selector.tooltips.mode_selector_tooltips_constants import ModeSelectorTooltipsConstants
from gui.prb_control.storages import makeQueueName
from gui.shared.system_factory import registerPrbInviteHtmlFormatter, registerPrbStorage, registerModeSelectorTooltips, registerModeNameKwargsGetterByPrb, registerModeNameKwargsGetterByQueue, registerModeNameKwargsGetterByBonusType, registerPrebattleConditionIconGetter, registerBattleResultStatsCtrl, registerIgnoredModeForAutoSelectVehicle, registerLobbyContexMenuOptionBuilder

def registerFunRandomOthersPrbParams():
    registerModeSelectorTooltips([
     ModeSelectorTooltipsConstants.FUN_RANDOM_CALENDAR_TOOLTIP,
     ModeSelectorTooltipsConstants.FUN_RANDOM_REWARDS], {R.views.fun_random.mono.lobby.tooltips.progression_tooltip(): FunRandomProgressionTooltipView})
    registerPrbStorage(makeQueueName(QUEUE_TYPE.FUN_RANDOM), FunRandomStorage())
    registerPrbInviteHtmlFormatter(PREBATTLE_TYPE.FUN_RANDOM, FunPrbInviteHtmlTextFormatter)
    registerModeNameKwargsGetterByQueue(QUEUE_TYPE.FUN_RANDOM, FunAssetPacksMixin.getModeNameKwargs)
    registerModeNameKwargsGetterByPrb(PREBATTLE_TYPE.FUN_RANDOM, FunAssetPacksMixin.getModeNameKwargs)
    registerModeNameKwargsGetterByBonusType(ARENA_BONUS_TYPE.FUN_RANDOM, FunAssetPacksMixin.getModeNameKwargs)
    registerPrebattleConditionIconGetter(ARENA_BONUS_TYPE.FUN_RANDOM, FunAssetPacksMixin.getPrebattleConditionIcon)
    registerBattleResultStatsCtrl(ARENA_BONUS_TYPE.FUN_RANDOM, FunBattleResultStatsCtrl)
    registerIgnoredModeForAutoSelectVehicle([FUNCTIONAL_FLAG.FUN_RANDOM])
    registerLobbyContexMenuOptionBuilder(disableInviteFromFullFunSquad)