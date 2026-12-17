package net.wg.gui.battle.views.vehicleMarkers.statusMarkers.mechanic
{
   import fl.motion.easing.Cubic;
   import net.wg.data.constants.InvalidationType;
   import net.wg.data.constants.Values;
   import net.wg.gui.battle.views.vehicleMarkers.statusMarkers.MarkerTimer;
   import scaleform.clik.motion.Tween;
   
   public class MechanicMarkerTimer extends MarkerTimer
   {
      
      private static const TIMER_VISIBILITY_INV:uint = InvalidationType.SYSTEM_FLAGS_BORDER << 1;
      
      private static const TWEEN_DURATION:uint = 70;
       
      
      private var _showTimer:Boolean = true;
      
      private var _timerTween:Tween = null;
      
      public function MechanicMarkerTimer()
      {
         super();
      }
      
      override protected function draw() : void
      {
         super.draw();
         if(isInvalid(TIMER_VISIBILITY_INV))
         {
            this.changeTimerVisibility(this._showTimer);
         }
      }
      
      override protected function onDispose() : void
      {
         this.clearTweens();
         super.onDispose();
      }
      
      private function changeTimerVisibility(param1:Boolean) : void
      {
         this._timerTween = new Tween(TWEEN_DURATION,timerTf,{"alpha":(!!param1 ? Values.DEFAULT_ALPHA : Values.ZERO)},{
            "ease":Cubic.easeInOut,
            "fastTransform":false,
            "onComplete":this.onTweenCompleted
         });
         this._timerTween.paused = false;
      }
      
      private function onTweenCompleted() : void
      {
         if(!this._showTimer)
         {
            timerTf.text = "";
         }
      }
      
      override protected function updateTimerValue() : void
      {
         if(this._showTimer)
         {
            super.updateTimerValue();
         }
      }
      
      override protected function updateTimerColor() : void
      {
         if(this._showTimer)
         {
            super.updateTimerColor();
         }
      }
      
      public function updateTimerVisibility(param1:Boolean) : void
      {
         if(this._showTimer != param1)
         {
            this._showTimer = param1;
            timeLeft = 0;
            invalidate(TIMER_VISIBILITY_INV);
         }
      }
      
      private function clearTweens() : void
      {
         if(this._timerTween)
         {
            this._timerTween.paused = true;
            this._timerTween.dispose();
            this._timerTween = null;
         }
      }
   }
}
