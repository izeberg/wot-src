package net.wg.gui.battle.views.widgetsPanel.replaceableStacks
{
   import flash.display.FrameLabel;
   import flash.display.MovieClip;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class Accumulation extends MovieClip implements IDisposable
   {
      
      private static const IDLE_FRAME:String = "idle";
      
      private static const STACK_FRAME_PREFIX:String = "stack";
      
      private static const CAP_FRAME:String = "cap";
       
      
      public var top:MovieClip = null;
      
      public var bottom:MovieClip = null;
      
      private var _isGlowVisible:Boolean = true;
      
      private var _isDisposed:Boolean = false;
      
      public function Accumulation()
      {
         super();
      }
      
      private static function getPoseLabel(param1:int, param2:int) : String
      {
         if(param1 >= param2)
         {
            return CAP_FRAME;
         }
         if(param1 <= 0)
         {
            return IDLE_FRAME;
         }
         return STACK_FRAME_PREFIX + (param1 + 1);
      }
      
      private static function getFrameAfterLabel(param1:MovieClip, param2:String) : int
      {
         var _loc3_:FrameLabel = null;
         for each(_loc3_ in param1.currentLabels)
         {
            if(_loc3_.name == param2)
            {
               return _loc3_.frame + 1;
            }
         }
         DebugUtils.LOG_ERROR("Accumulation: frame label not found " + param2);
         return param1.currentFrame;
      }
      
      public function setup() : void
      {
         this.top.gotoAndStop(IDLE_FRAME);
         this.bottom.gotoAndStop(IDLE_FRAME);
         this.applyGlow(this.top);
         this.applyGlow(this.bottom);
      }
      
      public function setGlowVisible(param1:Boolean) : void
      {
         this._isGlowVisible = param1;
         this.applyGlow(this.top);
         this.applyGlow(this.bottom);
      }
      
      public function setCapacity(param1:int) : void
      {
         gotoAndStop(CAP_FRAME + param1);
         this.setup();
      }
      
      public function setPoses(param1:int, param2:int, param3:int) : void
      {
         this.setBandPose(this.top,param1,param3);
         this.setBandPose(this.bottom,param2,param3);
      }
      
      public function animate(param1:int, param2:int, param3:int, param4:int, param5:int) : void
      {
         this.animateBand(this.top,param1,param2,param5);
         this.animateBand(this.bottom,param3,param4,param5);
      }
      
      public function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this._isDisposed = true;
         this.top = null;
         this.bottom = null;
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      private function applyGlow(param1:MovieClip) : void
      {
         if(param1.glow)
         {
            param1.glow.visible = this._isGlowVisible;
         }
      }
      
      private function setBandPose(param1:MovieClip, param2:int, param3:int) : void
      {
         param1.gotoAndStop(getPoseLabel(param2,param3));
         this.applyGlow(param1);
      }
      
      private function animateBand(param1:MovieClip, param2:int, param3:int, param4:int) : void
      {
         if(param2 == param3)
         {
            return;
         }
         if(param2 == param3 + 1)
         {
            param1.gotoAndPlay(getFrameAfterLabel(param1,getPoseLabel(param3,param4)));
            this.applyGlow(param1);
         }
         else
         {
            this.setBandPose(param1,param2,param4);
         }
      }
   }
}
