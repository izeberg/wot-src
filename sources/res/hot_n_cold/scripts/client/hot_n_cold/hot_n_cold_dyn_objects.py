from __future__ import absolute_import
import CGF
from dyn_objects_cache import DynObjectsBase
from hot_n_cold_constants import HOT_N_COLD_ATTACHMENT_PREFAB
_PREFABS = [
 HOT_N_COLD_ATTACHMENT_PREFAB]

class HotNColdDynObjects(DynObjectsBase):

    def init(self, dataSection):
        if self._initialized:
            return
        CGF.cachePrefabs(_PREFABS)
        super(HotNColdDynObjects, self).init(dataSection)

    def clear(self):
        if self._initialized:
            CGF.removePrefabsFromCache(_PREFABS)
            self._initialized = False
        super(HotNColdDynObjects, self).clear()

    def destroy(self):
        self.clear()
        super(HotNColdDynObjects, self).destroy()