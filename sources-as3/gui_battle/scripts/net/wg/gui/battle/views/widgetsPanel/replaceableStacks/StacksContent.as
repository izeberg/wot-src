package net.wg.gui.battle.views.widgetsPanel.replaceableStacks
{
   import flash.display.MovieClip;
   import flash.geom.ColorTransform;
   import net.wg.data.constants.Values;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class StacksContent extends MovieClip implements IDisposable
   {
      
      private static const CAPACITY_FRAME_PREFIX:String = "cap";
      
      private static const ARROW_OFF_ALPHA:Number = 0.12;
      
      private static const ARROW_LIT_TRANSFORM:ColorTransform = new ColorTransform(1,0.92,0.6,1,60,0,0,0);
      
      private static const ARROW_NORMAL_TRANSFORM:ColorTransform = new ColorTransform();
      
      private static const TOP_ARROW_STATE_FLAG:int = 1;
      
      private static const BOTTOM_ARROW_STATE_FLAG:int = 2;
      
      private static const SLIDER_STATE_FLAG:int = 4;
      
      private static const HAS_STACKS_STATE_FLAG:int = 8;
      
      private static const CENTER_LINE_HIDDEN:int = 0;
      
      private static const CENTER_LINE_STACKS:int = 1;
      
      private static const CENTER_LINE_SLIDER:int = 2;
       
      
      public var midAsset:MovieClip = null;
      
      public var fullMidAsset:MovieClip = null;
      
      public var topArrow:MovieClip = null;
      
      public var bottomArrow:MovieClip = null;
      
      public var topMark:MovieClip = null;
      
      public var bottomMark:MovieClip = null;
      
      public var backgroundLine:MovieClip = null;
      
      private var _extremesState:int = -1;
      
      private var _centerLineState:int = -1;
      
      private var _isDisposed:Boolean = false;
      
      public function StacksContent()
      {
         super();
      }
      
      private static function applyAlpha(param1:MovieClip, param2:Number) : void
      {
         param1.alpha = param2;
         param1.visible = param2 > 0;
      }
      
      public function setup() : void
      {
         this.midAsset.visible = false;
         this.fullMidAsset.visible = false;
         this.topArrow.visible = false;
         this.bottomArrow.visible = false;
         this.topMark.visible = false;
         this.bottomMark.visible = false;
      }
      
      public function setCapacity(param1:int) : void
      {
         this.backgroundLine.gotoAndStop(CAPACITY_FRAME_PREFIX + param1);
      }
      
      public function setCenterLineState(param1:Boolean, param2:Boolean) : void
      {
         var _loc3_:int = !!param1 ? int(CENTER_LINE_SLIDER) : (!!param2 ? int(CENTER_LINE_STACKS) : int(CENTER_LINE_HIDDEN));
         if(_loc3_ == this._centerLineState)
         {
            return;
         }
         this._centerLineState = _loc3_;
         applyAlpha(this.midAsset,_loc3_ == CENTER_LINE_STACKS ? Number(Values.DEFAULT_ALPHA) : Number(Values.ZERO));
         applyAlpha(this.fullMidAsset,_loc3_ == CENTER_LINE_SLIDER ? Number(Values.DEFAULT_ALPHA) : Number(Values.ZERO));
      }
      
      public function setExtremesState(param1:Boolean, param2:Boolean, param3:Boolean, param4:Boolean) : void
      {
         var _loc5_:int = 0;
         if(param2)
         {
            _loc5_ |= TOP_ARROW_STATE_FLAG;
         }
         if(param3)
         {
            _loc5_ |= BOTTOM_ARROW_STATE_FLAG;
         }
         if(param1)
         {
            _loc5_ |= SLIDER_STATE_FLAG;
         }
         if(param4)
         {
            _loc5_ |= HAS_STACKS_STATE_FLAG;
         }
         if(_loc5_ == this._extremesState)
         {
            return;
         }
         this._extremesState = _loc5_;
         applyAlpha(this.topMark,!!param1 ? Number(Values.DEFAULT_ALPHA) : Number(Values.ZERO));
         applyAlpha(this.bottomMark,!!param1 ? Number(Values.DEFAULT_ALPHA) : Number(Values.ZERO));
         this.topArrow.transform.colorTransform = !!param2 ? ARROW_LIT_TRANSFORM : ARROW_NORMAL_TRANSFORM;
         this.bottomArrow.transform.colorTransform = !!param3 ? ARROW_LIT_TRANSFORM : ARROW_NORMAL_TRANSFORM;
         applyAlpha(this.topArrow,!!param2 ? Number(Values.DEFAULT_ALPHA) : (!!param4 ? Number(ARROW_OFF_ALPHA) : Number(Values.ZERO)));
         applyAlpha(this.bottomArrow,!!param3 ? Number(Values.DEFAULT_ALPHA) : (!!param4 ? Number(ARROW_OFF_ALPHA) : Number(Values.ZERO)));
      }
      
      public function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this._isDisposed = true;
         this.midAsset = null;
         this.fullMidAsset = null;
         this.topArrow = null;
         this.bottomArrow = null;
         this.topMark = null;
         this.bottomMark = null;
         this.backgroundLine = null;
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
   }
}
