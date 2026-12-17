from __future__ import absolute_import
import logging
from last_stand.gui.impl.battle.carousel_widget_view import CarouselWidgetView
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
_logger = logging.getLogger(__name__)

class CarouselWidget(InjectComponentAdaptor):

    def dispose(self):
        super(CarouselWidget, self)._dispose()

    def _makeInjectView(self):
        return CarouselWidgetView()