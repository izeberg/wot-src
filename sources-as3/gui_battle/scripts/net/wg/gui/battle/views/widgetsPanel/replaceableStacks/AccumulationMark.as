package net.wg.gui.battle.views.widgetsPanel.replaceableStacks
{
   import flash.display.MovieClip;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class AccumulationMark extends MovieClip implements IDisposable
   {
      
      private static const IDLE_FRAME:String = "idle";
      
      private static const MERGE_FRAME:String = "full";
      
      private static const MERGE_LIGHT_UP_FRAME:int = 42;
      
      private static const SLIDER_EXTREME_ANGLE_DEG:Number = 9;
       
      
      public var fullMark:FullMark = null;
      
      public var accumulation:Accumulation = null;
      
      private var _mergeCallback:Function = null;
      
      private var _isDisposed:Boolean = false;
      
      public function AccumulationMark()
      {
         super();
      }
      
      public function setCapacity(param1:int) : void
      {
         this.accumulation.setCapacity(param1);
         this.fullMark.setCapacity(param1);
      }
      
      public function setGlowVisible(param1:Boolean) : void
      {
         this.accumulation.setGlowVisible(param1);
         this.fullMark.setGlowVisible(param1);
      }
      
      public function setup() : void
      {
         this.fullMark.setup();
         gotoAndStop(IDLE_FRAME);
         addFrameScript(MERGE_LIGHT_UP_FRAME,this.onMergeLightUp);
         this.accumulation.setup();
      }
      
      public function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this._isDisposed = true;
         addFrameScript(MERGE_LIGHT_UP_FRAME,null);
         this._mergeCallback = null;
         stop();
         if(this.accumulation)
         {
            this.accumulation.dispose();
         }
         if(this.fullMark)
         {
            this.fullMark.dispose();
         }
         this.fullMark = null;
         this.accumulation = null;
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      public function playMerge(param1:Function) : void
      {
         this._mergeCallback = param1;
         this.fullMark.playAppearBlink();
         this.fullMark.playAppear();
         gotoAndPlay(MERGE_FRAME);
      }
      
      public function finalizeMerge() : void
      {
         if(currentFrame != totalFrames)
         {
            gotoAndStop(totalFrames);
         }
         this.fullMark.shown();
         this.fireMergeCallback();
      }
      
      public function resetToStacks() : void
      {
         this._mergeCallback = null;
         gotoAndStop(IDLE_FRAME);
         this.fullMark.idle();
      }
      
      public function setBandPoses(param1:int, param2:int, param3:int) : void
      {
         this.accumulation.setPoses(param1,param2,param3);
      }
      
      public function animateBands(param1:int, param2:int, param3:int, param4:int, param5:int) : void
      {
         this.accumulation.animate(param1,param2,param3,param4,param5);
      }
      
      public function angleForStacks(param1:int, param2:int, param3:int) : Number
      {
         return -(param1 - param2) * SLIDER_EXTREME_ANGLE_DEG / param3;
      }
      
      private function onMergeLightUp() : void
      {
         this.fireMergeCallback();
      }
      
      private function fireMergeCallback() : void
      {
         if(this._mergeCallback == null)
         {
            return;
         }
         var _loc1_:Function = this._mergeCallback;
         this._mergeCallback = null;
         _loc1_();
      }
      
      public function get sliderAngle() : Number
      {
         return this.fullMark.slideAngle;
      }
      
      public function set sliderAngle(param1:Number) : void
      {
         this.fullMark.slideAngle = param1;
      }
   }
}
