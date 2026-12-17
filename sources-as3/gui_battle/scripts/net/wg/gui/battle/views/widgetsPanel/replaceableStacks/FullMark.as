package net.wg.gui.battle.views.widgetsPanel.replaceableStacks
{
   import flash.display.MovieClip;
   import flash.geom.Matrix;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class FullMark extends MovieClip implements IDisposable
   {
      
      private static const CAPACITY_FRAME_PREFIX:String = "cap";
      
      private static const IDLE_FRAME:String = "idle";
      
      private static const APPEAR_FRAME:String = "appear";
      
      private static const SHOWN_FRAME:String = "shown";
      
      private static const ARC_CENTER_X:Number = -321.45;
      
      private static const ARC_CENTER_Y:Number = 47.15;
      
      private static const DEG_TO_RAD:Number = Math.PI / 180;
       
      
      public var asset:FullMarkAsset = null;
      
      private var _angle:Number = 0;
      
      private var _baseMatrix:Matrix = null;
      
      private var _isDisposed:Boolean = false;
      
      public function FullMark()
      {
         super();
      }
      
      public function setup() : void
      {
         this.captureBaseMatrix();
         this.asset.setup();
         gotoAndStop(IDLE_FRAME);
      }
      
      public function playAppear() : void
      {
         gotoAndPlay(APPEAR_FRAME);
      }
      
      public function idle() : void
      {
         gotoAndStop(IDLE_FRAME);
      }
      
      public function shown() : void
      {
         gotoAndStop(SHOWN_FRAME);
         this.asset.showGlow();
      }
      
      public function setCapacity(param1:int) : void
      {
         this.asset.gotoAndStop(CAPACITY_FRAME_PREFIX + param1);
      }
      
      public function playAppearBlink() : void
      {
         this.asset.playBlink();
      }
      
      public function setGlowVisible(param1:Boolean) : void
      {
         this.asset.setGlowVisible(param1);
      }
      
      private function captureBaseMatrix() : void
      {
         this._baseMatrix = this.transform.matrix.clone();
      }
      
      public function get slideAngle() : Number
      {
         return this._angle;
      }
      
      public function set slideAngle(param1:Number) : void
      {
         if(this._baseMatrix == null)
         {
            return;
         }
         this._angle = param1;
         var _loc2_:Number = ARC_CENTER_X + this._baseMatrix.tx;
         var _loc3_:Number = ARC_CENTER_Y + this._baseMatrix.ty;
         var _loc4_:Matrix = this._baseMatrix.clone();
         _loc4_.translate(-_loc2_,-_loc3_);
         _loc4_.rotate(param1 * DEG_TO_RAD);
         _loc4_.translate(_loc2_,_loc3_);
         transform.matrix = _loc4_;
      }
      
      public function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this._isDisposed = true;
         if(this.asset)
         {
            this.asset.dispose();
         }
         this._baseMatrix = null;
         this.asset = null;
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
   }
}
