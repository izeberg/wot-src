package net.wg.gui.battle.views.vehicleMarkers.statusMarkers.mechanic
{
   import net.wg.gui.battle.views.vehicleMarkers.statusMarkers.VehicleStatusMarker;
   
   public class VehicleMechanicStatusMarker extends VehicleStatusMarker
   {
       
      
      private var _timer:MechanicMarkerTimer = null;
      
      public function VehicleMechanicStatusMarker()
      {
         super();
      }
      
      override protected function initialize() : void
      {
         super.initialize();
         this._timer = MechanicMarkerTimer(timer);
      }
      
      override public function updateCountdownTimer(param1:Boolean, param2:Boolean) : void
      {
         super.updateCountdownTimer(param1,param2);
         if(hasTimer)
         {
            this._timer.updateTimerVisibility(param2);
         }
      }
      
      override protected function invalidateVisibility(param1:Boolean) : void
      {
         super.invalidateVisibility(param1);
         if(!param1)
         {
            this._timer.updateTimerVisibility(false);
         }
      }
      
      override protected function onDispose() : void
      {
         this._timer = null;
         super.onDispose();
      }
   }
}
