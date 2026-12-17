package net.wg.gui.battle.views.vehicleMarkers
{
   public class AnimateExplosion extends HealthBarAnimatedPart
   {
       
      
      private var _lastColor:String = null;
      
      private var _lastDamageType:String = null;
      
      public function AnimateExplosion()
      {
         super();
         partType = VehicleMarkersConstants.HB_ANIMATED_PART_EXPLOSION;
      }
      
      public function setColorAndDamageType(param1:String, param2:String) : void
      {
         if(param1 == this._lastColor && param2 == this._lastDamageType)
         {
            return;
         }
         this._lastColor = param1;
         this._lastDamageType = param2;
         setAnimationType(param1 + "_" + param2);
      }
   }
}
