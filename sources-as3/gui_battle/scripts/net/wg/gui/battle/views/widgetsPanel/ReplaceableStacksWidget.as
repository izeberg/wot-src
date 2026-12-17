package net.wg.gui.battle.views.widgetsPanel
{
   import com.gskinner.motion.GTweener;
   import com.gskinner.motion.easing.Quintic;
   import com.gskinner.motion.easing.Sine;
   import flash.display.MovieClip;
   import net.wg.data.constants.InvalidationType;
   import net.wg.data.constants.generated.CROSSHAIR_VIEW_ID;
   import net.wg.gui.battle.views.widgetsPanel.replaceableStacks.AccumulationMark;
   import net.wg.gui.battle.views.widgetsPanel.replaceableStacks.StacksContent;
   import net.wg.gui.battle.views.widgetsPanel.replaceableStacks.ValueIndicator;
   import net.wg.infrastructure.base.meta.IReplaceableStacksWidgetMeta;
   import net.wg.infrastructure.base.meta.impl.ReplaceableStacksWidgetMeta;
   
   public class ReplaceableStacksWidget extends ReplaceableStacksWidgetMeta implements IReplaceableStacksWidgetMeta
   {
      
      private static const CENTER_LINE_LOCAL_X:Number = 354;
      
      private static const CENTER_LINE_LOCAL_Y:Number = 2;
      
      private static const GAUGE_SCALE_ARCADE:Number = 0.83;
      
      private static const GAUGE_SCALE_SNIPER:Number = 1;
      
      private static const CROSSHAIR_OFFSET_ARCADE_X:Number = 274;
      
      private static const VALUES_OFFSET_ARCADE_X:Number = 20;
      
      private static const CROSSHAIR_OFFSET_SNIPER_X:Number = 380;
      
      private static const SLOT_ARCADE_X:Number = 0;
      
      private static const SLOT_ARCADE_Y:Number = -4;
      
      private static const SLOT_SNIPER_X:Number = 0;
      
      private static const SLOT_SNIPER_Y:Number = -3;
      
      private static const SLIDE_TIME:Number = 0.55;
      
      private static const NUDGE_DIR_UP:int = -1;
      
      private static const NUDGE_DIR_DOWN:int = 1;
      
      private static const NUDGE_ANGLE_DEG:Number = 1.2;
      
      private static const NUDGE_DELAY:Number = 0.15;
      
      private static const NUDGE_OUT_TIME:Number = 0.36;
      
      private static const NUDGE_BACK_TIME:Number = 0.84;
      
      private static const DEFAULT_CAPACITY:int = 4;
      
      private static const MIN_CAPACITY:int = 2;
      
      private static const MAX_CAPACITY:int = 5;
       
      
      public var accumulationMark:AccumulationMark = null;
      
      public var background:StacksContent = null;
      
      public var buffValue1:ValueIndicator = null;
      
      public var buffValue2:ValueIndicator = null;
      
      private var _capacity:int = 4;
      
      private var _backgroundBaseX:Number = 0;
      
      private var _backgroundBaseY:Number = 0;
      
      private var _accumulationMarkBaseX:Number = 0;
      
      private var _accumulationMarkBaseY:Number = 0;
      
      private var _damageStacks:int = 0;
      
      private var _penetrationStacks:int = 0;
      
      private var _isSliderState:Boolean = false;
      
      private var _isNoShells:Boolean = false;
      
      public function ReplaceableStacksWidget()
      {
         super();
         this._backgroundBaseX = this.background.x;
         this._backgroundBaseY = this.background.y;
         this._accumulationMarkBaseX = this.accumulationMark.x;
         this._accumulationMarkBaseY = this.accumulationMark.y;
         this.applyCapacity();
         this.accumulationMark.setup();
         this.background.setup();
         this.buffValue2.setup(true);
         this.buffValue1.setup(false);
      }
      
      private static function applyGaugeScale(param1:MovieClip, param2:Number, param3:Number, param4:Number) : void
      {
         param1.scaleX = param1.scaleY = param4;
         param1.x = Math.round(CENTER_LINE_LOCAL_X - (CENTER_LINE_LOCAL_X - param2) * param4);
         param1.y = Math.round(CENTER_LINE_LOCAL_Y - (CENTER_LINE_LOCAL_Y - param3) * param4);
      }
      
      override protected function draw() : void
      {
         super.draw();
         if(isInvalid(InvalidationType.SIZE))
         {
            this.updateLayout();
         }
      }
      
      override protected function onDispose() : void
      {
         if(this.accumulationMark)
         {
            GTweener.removeTweens(this.accumulationMark);
            this.accumulationMark.dispose();
         }
         if(this.background)
         {
            this.background.dispose();
         }
         if(this.buffValue1)
         {
            this.buffValue1.dispose();
         }
         if(this.buffValue2)
         {
            this.buffValue2.dispose();
         }
         this.accumulationMark = null;
         this.background = null;
         this.buffValue1 = null;
         this.buffValue2 = null;
         super.onDispose();
      }
      
      public function as_setCapacity(param1:int) : void
      {
         if(param1 < MIN_CAPACITY || param1 > MAX_CAPACITY)
         {
            DebugUtils.LOG_ERROR("ReplaceableStacksWidget: unsupported capacity " + param1);
            return;
         }
         this._capacity = param1;
         this.applyCapacity();
         this.applyInstant(this._damageStacks + this._penetrationStacks >= this._capacity);
         this.updateBackground();
      }
      
      public function as_updateStacks(param1:int, param2:int, param3:Boolean) : void
      {
         var _loc4_:int = this._damageStacks;
         var _loc5_:int = this._penetrationStacks;
         this._damageStacks = param1;
         this._penetrationStacks = param2;
         var _loc6_:Boolean = param1 + param2 >= this._capacity;
         if(!param3)
         {
            this.applyInstant(_loc6_);
            this.updateBackground();
            return;
         }
         if(_loc6_ && !this._isSliderState)
         {
            this._isSliderState = true;
            this.accumulationMark.sliderAngle = this.sliderTargetAngle;
            this.accumulationMark.animateBands(param1,_loc4_,param2,_loc5_,this._capacity);
            this.accumulationMark.playMerge(this.updateBackground);
            return;
         }
         if(_loc6_)
         {
            GTweener.removeTweens(this.accumulationMark);
            this.accumulationMark.finalizeMerge();
            GTweener.to(this.accumulationMark,SLIDE_TIME,{"sliderAngle":this.sliderTargetAngle},{"ease":Quintic.easeInOut});
         }
         else
         {
            if(this._isSliderState)
            {
               this._isSliderState = false;
               GTweener.removeTweens(this.accumulationMark);
               this.accumulationMark.resetToStacks();
               this.accumulationMark.setBandPoses(_loc4_,_loc5_,this._capacity);
            }
            this.accumulationMark.animateBands(param1,_loc4_,param2,_loc5_,this._capacity);
         }
         this.updateBackground();
      }
      
      public function as_setValues(param1:int, param2:int, param3:Boolean, param4:Boolean, param5:Boolean, param6:Boolean) : void
      {
         this.buffValue2.setValue(param1,param3,this._damageStacks > 0,param5);
         this.buffValue1.setValue(param2,param4,this._penetrationStacks > 0,param6);
      }
      
      public function as_stacksCapHit() : void
      {
         if(this._damageStacks >= this._capacity)
         {
            this.playExtremeNudge(NUDGE_DIR_UP);
         }
         else if(this._penetrationStacks >= this._capacity)
         {
            this.playExtremeNudge(NUDGE_DIR_DOWN);
         }
      }
      
      public function as_setNoShellsState(param1:Boolean) : void
      {
         if(this._isNoShells == param1)
         {
            return;
         }
         this._isNoShells = param1;
         this.buffValue2.setNoShellsState(this._isNoShells);
         this.buffValue1.setNoShellsState(this._isNoShells);
      }
      
      private function applyCapacity() : void
      {
         this.accumulationMark.setCapacity(this._capacity);
         this.background.setCapacity(this._capacity);
      }
      
      private function get sliderTargetAngle() : Number
      {
         return this.accumulationMark.angleForStacks(this._damageStacks,this._penetrationStacks,this._capacity);
      }
      
      private function updateLayout() : void
      {
         var _loc1_:Boolean = false;
         _loc1_ = crosshairType == CROSSHAIR_VIEW_ID.ARCADE;
         var _loc2_:Number = !!_loc1_ ? Number(CROSSHAIR_OFFSET_ARCADE_X) : Number(CROSSHAIR_OFFSET_SNIPER_X);
         x = _loc2_ - (!!_loc1_ ? SLOT_ARCADE_X : SLOT_SNIPER_X) - CENTER_LINE_LOCAL_X;
         y = -(!!_loc1_ ? SLOT_ARCADE_Y : SLOT_SNIPER_Y) - CENTER_LINE_LOCAL_Y;
         var _loc3_:Number = !!_loc1_ ? Number(VALUES_OFFSET_ARCADE_X) : Number(0);
         this.buffValue1.setOffsetX(_loc3_);
         this.buffValue2.setOffsetX(_loc3_);
         var _loc4_:Number = !!_loc1_ ? Number(GAUGE_SCALE_ARCADE) : Number(GAUGE_SCALE_SNIPER);
         applyGaugeScale(this.background,this._backgroundBaseX,this._backgroundBaseY,_loc4_);
         applyGaugeScale(this.accumulationMark,this._accumulationMarkBaseX,this._accumulationMarkBaseY,_loc4_);
      }
      
      private function playExtremeNudge(param1:int) : void
      {
         GTweener.removeTweens(this.accumulationMark);
         this.accumulationMark.sliderAngle = this.sliderTargetAngle;
         GTweener.to(this.accumulationMark,NUDGE_OUT_TIME,{"sliderAngle":this.sliderTargetAngle + param1 * NUDGE_ANGLE_DEG},{
            "ease":Quintic.easeIn,
            "delay":NUDGE_DELAY,
            "onComplete":this.onNudgeOutComplete
         });
      }
      
      private function onNudgeOutComplete(param1:Object = null) : void
      {
         GTweener.removeTweens(this.accumulationMark);
         GTweener.to(this.accumulationMark,NUDGE_BACK_TIME,{"sliderAngle":this.sliderTargetAngle},{"ease":Sine.easeOut});
      }
      
      private function applyInstant(param1:Boolean) : void
      {
         GTweener.removeTweens(this.accumulationMark);
         this._isSliderState = param1;
         if(param1)
         {
            this.accumulationMark.finalizeMerge();
            this.accumulationMark.sliderAngle = this.sliderTargetAngle;
         }
         else
         {
            this.accumulationMark.resetToStacks();
            this.accumulationMark.setBandPoses(this._damageStacks,this._penetrationStacks,this._capacity);
         }
      }
      
      private function updateBackground() : void
      {
         var _loc1_:Boolean = this._damageStacks + this._penetrationStacks > 0;
         this.background.setCenterLineState(this._isSliderState,_loc1_);
         this.background.setExtremesState(this._isSliderState,this._isSliderState && this._damageStacks < this._capacity,this._isSliderState && this._penetrationStacks < this._capacity,_loc1_);
      }
   }
}
