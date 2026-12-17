package net.wg.gui.battle.views.widgetsPanel.mobilityRamming
{
   import flash.display.MovieClip;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class MobilityRammingProgress extends MovieClip implements IDisposable
   {
      
      private static const DELTA_ARC:Number = 38.2;
      
      private static const PROGRESS_ANIM_THRESHOLD:Number = 0.1;
      
      private static const LABEL_APPEAR:String = "appear";
       
      
      public var progressOn:MovieClip = null;
      
      public var progressActive:MovieClip = null;
      
      public var progressDelta:MovieClip = null;
      
      public var progressUnavailable:MovieClip = null;
      
      private var _isDisposed:Boolean = false;
      
      private var _progress:Number = 0;
      
      public function MobilityRammingProgress()
      {
         super();
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      public function dispose() : void
      {
         this.progressActive = null;
         this.progressOn = null;
         this.progressDelta = null;
         this.progressUnavailable = null;
         this._isDisposed = true;
      }
      
      public function setProgress(param1:Number, param2:Boolean) : void
      {
         if(!param2 && param1 - this._progress > PROGRESS_ANIM_THRESHOLD)
         {
            this.runDeltaAnimation(param1);
         }
         this.animateProgress(this.progressActive,param1);
         this.animateProgress(this.progressOn,param1);
         this.animateProgress(this.progressUnavailable,param1);
         this._progress = param1;
      }
      
      private function runDeltaAnimation(param1:Number) : void
      {
         var _loc2_:Number = NaN;
         var _loc3_:Number = NaN;
         var _loc4_:Number = NaN;
         _loc2_ = this._progress;
         _loc3_ = param1;
         _loc4_ = Math.max(0,_loc3_ - _loc2_);
         var _loc5_:int = (this.progressDelta.totalFrames - 1) * _loc4_ + 1;
         var _loc6_:int = -DELTA_ARC * _loc2_;
         this.progressDelta.gotoAndStop(_loc5_);
         this.progressDelta.rotation = _loc6_;
         this.progressDelta.content.gotoAndPlay(LABEL_APPEAR);
      }
      
      private function animateProgress(param1:MovieClip, param2:Number) : void
      {
         if(!param1)
         {
            return;
         }
         var _loc3_:int = (param1.totalFrames - 1) * param2 + 1;
         param1.gotoAndStop(_loc3_);
      }
   }
}
