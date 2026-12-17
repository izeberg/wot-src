from __future__ import absolute_import
import typing
from gui.impl.lobby.tank_setup.array_providers.consumable import ConsumableDeviceProvider
from gui.shared.utils.requesters import REQ_CRITERIA
from gui.impl import backport
from gui.impl.gen import R
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.fitting_item import FittingItem
    from gui.shared.gui_items.vehicle_equipment import _Equipment

class LSConsumableProvider(ConsumableDeviceProvider):
    INCLUDE_TAGS = frozenset(['LS_equipment', 'notForRegularSlot'])
    EXCLUDE_TAGS = frozenset(['LS_emptySlot'])

    def createSlot(self, item, ctx):
        model = super(LSConsumableProvider, self).createSlot(item, ctx)
        itemDescription = item.shortDescription
        variant = item.descriptor.getVariant(self._getVehicle().descriptor)
        if variant and variant.usageCost > 0:
            itemDescription += backport.text(R.strings.artefacts.lsAbility.descr.usageCost(), cost=str(int(variant.usageCost)))
        model.setDescription(itemDescription)
        return model

    def _getItemCriteria(self):
        return REQ_CRITERIA.VEHICLE.HAS_TAGS(self.INCLUDE_TAGS) | ~REQ_CRITERIA.VEHICLE.HAS_ANY_TAG(self.EXCLUDE_TAGS) | ~REQ_CRITERIA.HIDDEN

    def _checkIsBuiltIn(self, item, slotID, layout):
        return False