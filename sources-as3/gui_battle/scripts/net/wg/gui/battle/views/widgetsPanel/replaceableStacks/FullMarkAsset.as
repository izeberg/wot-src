package net.wg.gui.battle.views.widgetsPanel.replaceableStacks
{
   import flash.display.MovieClip;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class FullMarkAsset extends MovieClip implements IDisposable
   {
      
      private static const IDLE_FRAME:String = "idle";
      
      private static const BLINK_FRAME:String = "blink";
       
      
      public var glow:MovieClip = null;
      
      private var _isDisposed:Boolean = false;
      
      public function FullMarkAsset()
      {
         super();
      }
      
      public function setup() : void
      {
         this.glow.gotoAndStop(IDLE_FRAME);
      }
      
      public function playBlink() : void
      {
         this.glow.gotoAndPlay(BLINK_FRAME);
      }
      
      public function showGlow() : void
      {
         this.glow.gotoAndStop(this.glow.totalFrames);
      }
      
      public function setGlowVisible(param1:Boolean) : void
      {
         this.glow.visible = param1;
      }
      
      public function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this._isDisposed = true;
         this.glow.stop();
         this.glow = null;
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
   }
}
