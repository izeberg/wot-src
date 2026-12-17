package net.wg.gui.battle.views.widgetsPanel.hpRecovery
{
   import com.gskinner.motion.GTweener;
   import com.gskinner.motion.easing.Cubic;
   import com.gskinner.motion.easing.Linear;
   import flash.display.MovieClip;
   import flash.display.Sprite;
   import flash.utils.getTimer;
   import net.wg.data.constants.Time;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class HpRecoveryIconAnimation extends Sprite implements IDisposable
   {
      
      private static const ICON_SCALE_PRESS:Number = 1.15;
      
      private static const ICON_SCALE_RELEASE:Number = 1;
       
      
      public var icon:MovieClip;
      
      private var _isDisposed:Boolean = false;
      
      private var _pressStartTime:int = -1;
      
      public function HpRecoveryIconAnimation()
      {
         super();
      }
      
      protected function onDispose() : void
      {
         GTweener.removeTweens(this.icon);
         this.icon = null;
      }
      
      public final function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this.onDispose();
         this._isDisposed = true;
      }
      
      public final function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      public function onPress(param1:Number) : void
      {
         GTweener.removeTweens(this.icon);
         if(param1 == 0)
         {
            this.icon.scaleX = this.icon.scaleY = ICON_SCALE_PRESS;
         }
         else
         {
            GTweener.to(this.icon,param1,{
               "scaleX":ICON_SCALE_PRESS,
               "scaleY":ICON_SCALE_PRESS
            },{"ease":Linear.easeNone});
            this._pressStartTime = getTimer();
         }
      }
      
      public function onRelease() : void
      {
         GTweener.removeTweens(this.icon);
         if(this._pressStartTime > 0)
         {
            GTweener.to(this.icon,(getTimer() - this._pressStartTime >> 1) / Time.MILLISECOND_IN_SECOND,{
               "scaleX":ICON_SCALE_RELEASE,
               "scaleY":ICON_SCALE_RELEASE
            },{"ease":Cubic.easeOut});
         }
         else
         {
            this.icon.scaleX = this.icon.scaleY = ICON_SCALE_RELEASE;
         }
         this._pressStartTime = -1;
      }
   }
}
