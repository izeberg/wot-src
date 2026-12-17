package net.wg.gui.battle.views.widgetsPanel.replaceableStacks
{
   import com.gskinner.motion.GTweener;
   import com.gskinner.motion.easing.Sine;
   import flash.display.MovieClip;
   import flash.text.TextField;
   import flash.text.TextFormat;
   import net.wg.data.constants.Values;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class ValueIndicator extends MovieClip implements IDisposable
   {
      
      private static const IDLE_FRAME:String = "idle";
      
      private static const BLINK_FRAME:String = "blink";
      
      private static const NO_SHELLS_TEXT:String = "--";
      
      private static const ICON_DAMAGE_PREFIX:String = "damage_";
      
      private static const ICON_PENETRATION_PREFIX:String = "penetration_";
      
      private static const ICON_BRIGHT_POSTFIX:String = "full";
      
      private static const ICON_NORMAL_POSTFIX:String = "empty";
      
      private static const VALUE_FONT_SIZE:int = 16;
      
      private static const TEXT_COLOR:uint = 16774866;
      
      private static const NO_BONUS_COLOR:uint = 16777215;
      
      private static const MAX_SCALE:Number = 1.25;
      
      private static const MAX_SCALE_OVERSHOOT:Number = 1.1;
      
      private static const MAX_SCALE_TIME:Number = 0.25;
      
      private static const MAX_SCALE_SETTLE_TIME:Number = 0.15;
      
      private static const CONTENT_PIVOT_X:Number = -32;
      
      private static const CONTENT_PIVOT_Y:Number = 0;
      
      private static const MAX_TEXT_OFFSET_X:Number = -4;
      
      private static const MAX_TEXT_OFFSET_Y:Number = -1;
      
      private static const MAX_ICON_OFFSET_X:Number = -2;
      
      private static const BONUS_ALPHA:Number = 1;
      
      private static const NO_BONUS_ALPHA:Number = 0.5;
       
      
      public var valueText:TextField = null;
      
      public var icon:MovieClip = null;
      
      private var _isDamage:Boolean = false;
      
      private var _value:int = -1;
      
      private var _isMax:Boolean = false;
      
      private var _isNoShells:Boolean = false;
      
      private var _baseX:Number = 0;
      
      private var _baseY:Number = 0;
      
      private var _textBaseX:Number = 0;
      
      private var _textBaseY:Number = 0;
      
      private var _iconBaseX:Number = 0;
      
      private var _offsetX:Number = 0;
      
      private var _isDisposed:Boolean = false;
      
      public function ValueIndicator()
      {
         super();
      }
      
      private static function resolveTextAlpha(param1:Boolean) : Number
      {
         if(!param1)
         {
            return NO_BONUS_ALPHA;
         }
         return BONUS_ALPHA;
      }
      
      public function setup(param1:Boolean) : void
      {
         this._isDamage = param1;
         this._baseX = x;
         this._baseY = y;
         this._textBaseX = this.valueText.x;
         this._textBaseY = this.valueText.y;
         this._iconBaseX = this.icon.x;
         var _loc2_:TextFormat = this.valueText.getTextFormat();
         _loc2_.size = VALUE_FONT_SIZE;
         this.valueText.defaultTextFormat = _loc2_;
         this.valueText.setTextFormat(_loc2_);
         gotoAndStop(IDLE_FRAME);
      }
      
      public function setValue(param1:int, param2:Boolean, param3:Boolean, param4:Boolean) : void
      {
         var _loc5_:Boolean = this._value == Values.DEFAULT_INT;
         this.icon.gotoAndStop((!!this._isDamage ? ICON_DAMAGE_PREFIX : ICON_PENETRATION_PREFIX) + (!!param3 ? ICON_BRIGHT_POSTFIX : ICON_NORMAL_POSTFIX));
         this.valueText.text = !!this._isNoShells ? NO_SHELLS_TEXT : param1.toString();
         this.valueText.textColor = this.resolveTextColor(param3);
         this.valueText.alpha = resolveTextAlpha(param3);
         if(param2 != this._isMax || _loc5_)
         {
            this.applyMaxScale(param2,!_loc5_);
         }
         if(!_loc5_ && !this._isNoShells && param4)
         {
            gotoAndPlay(BLINK_FRAME);
         }
         this._value = param1;
         this._isMax = param2;
      }
      
      public function setOffsetX(param1:Number) : void
      {
         if(this._offsetX == param1)
         {
            return;
         }
         this._offsetX = param1;
         GTweener.removeTweens(this);
         this.applyScale(!!this._isMax ? Number(MAX_SCALE) : Number(Values.DEFAULT_SCALE));
      }
      
      public function setNoShellsState(param1:Boolean) : void
      {
         this._isNoShells = param1;
         if(param1)
         {
            this.valueText.text = NO_SHELLS_TEXT;
         }
         else if(this._value != Values.DEFAULT_INT)
         {
            this.valueText.text = this._value.toString();
         }
         else
         {
            this.valueText.text = Values.EMPTY_STR;
         }
      }
      
      public function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this._isDisposed = true;
         GTweener.removeTweens(this);
         this.valueText = null;
         this.icon = null;
      }
      
      public function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      private function resolveTextColor(param1:Boolean) : uint
      {
         if(this._isNoShells || !param1)
         {
            return NO_BONUS_COLOR;
         }
         return TEXT_COLOR;
      }
      
      private function applyMaxScale(param1:Boolean, param2:Boolean) : void
      {
         var _loc3_:Number = !!param1 ? Number(MAX_SCALE) : Number(Values.DEFAULT_SCALE);
         this.valueText.x = this._textBaseX + (!!param1 ? MAX_TEXT_OFFSET_X : 0);
         this.valueText.y = this._textBaseY + (!!param1 ? MAX_TEXT_OFFSET_Y : 0);
         this.icon.x = this._iconBaseX + (!!param1 ? MAX_ICON_OFFSET_X : 0);
         GTweener.removeTweens(this);
         if(!param2)
         {
            this.applyScale(_loc3_);
            return;
         }
         if(param1)
         {
            GTweener.to(this,MAX_SCALE_TIME,this.scaleTweenProps(_loc3_ * MAX_SCALE_OVERSHOOT),{
               "ease":Sine.easeOut,
               "onComplete":this.onOvershootComplete
            });
         }
         else
         {
            GTweener.to(this,MAX_SCALE_TIME,this.scaleTweenProps(_loc3_),{"ease":Sine.easeInOut});
         }
      }
      
      private function onOvershootComplete(param1:Object = null) : void
      {
         GTweener.to(this,MAX_SCALE_SETTLE_TIME,this.scaleTweenProps(MAX_SCALE),{"ease":Sine.easeInOut});
      }
      
      private function scaleTweenProps(param1:Number) : Object
      {
         return {
            "scaleX":param1,
            "scaleY":param1,
            "x":Math.round(this._baseX + this._offsetX + CONTENT_PIVOT_X * (1 - param1)),
            "y":Math.round(this._baseY + CONTENT_PIVOT_Y * (1 - param1))
         };
      }
      
      private function applyScale(param1:Number) : void
      {
         scaleX = scaleY = param1;
         x = Math.round(this._baseX + this._offsetX + CONTENT_PIVOT_X * (1 - param1));
         y = Math.round(this._baseY + CONTENT_PIVOT_Y * (1 - param1));
      }
   }
}
