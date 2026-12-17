from __future__ import absolute_import
from account_helpers import AccountSettings
from account_helpers.AccountSettings import CAROUSEL_FILTER_1, CAROUSEL_FILTER_2, CAROUSEL_FILTER_CLIENT_1
from gui.filters.carousel_filter import CarouselFilter
from last_stand.gui.ls_account_settings import AccountSettingsKeys

class LSBattleCarouselFilter(CarouselFilter):

    def __init__(self):
        super(LSBattleCarouselFilter, self).__init__()
        self._serverSections = ()
        self._clientSections = (CAROUSEL_FILTER_1, CAROUSEL_FILTER_2, CAROUSEL_FILTER_CLIENT_1)

    def save(self):
        pass

    def load(self):
        settings = AccountSettings.getSettings(AccountSettingsKeys.EVENT_KEY)
        defaultFilters = settings.get(AccountSettingsKeys.CAROUSEL_FILTER_DEF, {})
        if defaultFilters == {}:
            for section in self._clientSections:
                defaultFilters.update(AccountSettings.getFilterDefault(section))

        self._filters = defaultFilters