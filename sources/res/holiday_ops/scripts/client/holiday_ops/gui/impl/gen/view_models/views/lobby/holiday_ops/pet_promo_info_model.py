from frameworks.wulf import ViewModel

class PetPromoInfoModel(ViewModel):
    __slots__ = ('onChallengeSelect', 'onPurchaseSelect')
    PATH = 'coui://holiday_ops/gui/gameface/_dist/production/mono/plugins/holiday_ops/pet_promo_info/pet_promo_info.js'

    def __init__(self, properties=0, commands=2):
        super(PetPromoInfoModel, self).__init__(properties=properties, commands=commands)

    def _initialize(self):
        super(PetPromoInfoModel, self)._initialize()
        self.onChallengeSelect = self._addCommand('onChallengeSelect')
        self.onPurchaseSelect = self._addCommand('onPurchaseSelect')