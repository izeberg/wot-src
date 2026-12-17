from __future__ import absolute_import
import typing
from gui.impl.pub.view_component import ViewComponent
from gui.impl.pub.view_impl import TViewModel
if typing.TYPE_CHECKING:
    from typing import Any, Optional
    from gui.impl.lobby.vehicle_hub.vehicle_hub_main_view import VehicleHubCtx
    from sound_gui_manager import CommonSoundSpaceSettings

class VehicleHubFeaturePresenter(ViewComponent[TViewModel]):
    PLUGIN_PATH = ''
    _FEATURE_CTX_CLS = None

    @classmethod
    def getOwnCtx(cls, vhCtx):
        featureCtx = vhCtx.featureCtx
        if isinstance(featureCtx, cls._FEATURE_CTX_CLS or ()):
            return featureCtx
        else:
            return

    @classmethod
    def getSoundSpace(cls, vhCtx):
        return

    def setVehicleHubCtx(self, vhCtx):
        pass