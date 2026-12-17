package net.wg.gui.battle.views.vehicleMarkers.statusMarkers
{
   public class VehicleHpRestoreMarker extends VehicleAnimatedStatusBaseMarker
   {
      
      private static const HIDDEN_STATE_STOP_FRAME:int = 79;
       
      
      public function VehicleHpRestoreMarker()
      {
         super();
      }
      
      override protected function get hiddenStateStopFrame() : int
      {
         return HIDDEN_STATE_STOP_FRAME;
      }
   }
}
