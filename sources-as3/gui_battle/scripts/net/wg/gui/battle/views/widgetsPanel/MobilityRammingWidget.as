package net.wg.gui.battle.views.widgetsPanel
{
   import flash.display.BlendMode;
   import flash.display.DisplayObjectContainer;
   import flash.display.MovieClip;
   import flash.geom.Point;
   import net.wg.data.constants.InvalidationType;
   import net.wg.data.constants.Values;
   import net.wg.data.constants.generated.CROSSHAIR_VIEW_ID;
   import net.wg.data.constants.generated.MECHANICS_WIDGET_CONST;
   import net.wg.gui.battle.views.widgetsPanel.common.HotkeySettings;
   import net.wg.gui.battle.views.widgetsPanel.mobilityRamming.MobilityRammingButtonsContainer;
   import net.wg.gui.battle.views.widgetsPanel.mobilityRamming.MobilityRammingProgress;
   import net.wg.infrastructure.base.meta.IMobilityRammingWidgetMeta;
   import net.wg.infrastructure.base.meta.impl.MobilityRammingWidgetMeta;
   
   public class MobilityRammingWidget extends MobilityRammingWidgetMeta implements IMobilityRammingWidgetMeta
   {
      
      private static const ICON_IDLE_FRAME_LABEL:String = "idle";
      
      private static const ICON_READY_FRAME_LABEL:String = "ready";
      
      private static const ICON_ACTIVE_FRAME_LABEL:String = "active";
      
      private static const ICON_DISABLED_FRAME_LABEL:String = "disabled";
      
      private static const ARCADE_SCALE_FACTOR:Number = 0.6;
      
      private static const ACTIVE_ICON_SCALE_ARCADE:Number = 1.15;
      
      private static const ARCADE_POSITION_X:int = 64 - WidgetsPanel.MECHANICS_ARCADE_RIGHT_X;
      
      private static const ARCADE_POSITION_Y:int = 64 - WidgetsPanel.MECHANICS_ARCADE_RIGHT_Y;
      
      private static const SNIPER_SCALE_FACTOR:Number = 1;
      
      private static const ACTIVE_ICON_SCALE_SNIPER:Number = 1;
      
      private static const SNIPER_POSITION_X:int = 110 - WidgetsPanel.MECHANICS_SNIPER_RIGHT_X;
      
      private static const SNIPER_POSITION_Y:int = 110 - WidgetsPanel.MECHANICS_SNIPER_RIGHT_Y;
      
      private static const HOT_KEY_START_POS_X:int = 0;
      
      private static const HOT_KEY_START_POS_Y:int = -14;
      
      private static const HOTKEYS_DIM_ALPHA:Number = 0.2;
       
      
      public var energyProgress:MobilityRammingProgress = null;
      
      public var hotKeysContainer:MobilityRammingButtonsContainer = null;
      
      public var activeIcon:MovieClip = null;
      
      public var frame:MovieClip = null;
      
      private var _targetState:String = "";
      
      private var _targetLabelInternal:String = "";
      
      private var _isAvailable:Boolean = true;
      
      public function MobilityRammingWidget()
      {
         super();
      }
      
      public function as_setProgress(param1:Number, param2:Boolean) : void
      {
         this.energyProgress.setProgress(param1,param2);
      }
      
      override public function as_setState(param1:String, param2:Boolean) : void
      {
         this._targetState = param1;
         super.as_setState(param1,param2);
         if(this._targetLabelInternal != targetLabel)
         {
            this._targetLabelInternal = targetLabel;
            if(param2)
            {
               this.energyProgress.gotoAndStop(this._targetLabelInternal);
            }
            else
            {
               this.energyProgress.gotoAndPlay(this._targetLabelInternal);
            }
            this.updateButtonsPositions();
            this.updateButtonsState(param2);
         }
      }
      
      public function as_setAvailable(param1:Boolean) : void
      {
         this._isAvailable = param1;
         invalidateData();
      }
      
      override protected function configUI() : void
      {
         super.configUI();
         blendMode = BlendMode.SCREEN;
      }
      
      override protected function onDispose() : void
      {
         this.energyProgress.dispose();
         this.energyProgress = null;
         if(this.hotKeysContainer != null)
         {
            this.hotKeysContainer.dispose();
            this.hotKeysContainer = null;
         }
         this.frame = null;
         this.activeIcon = null;
      }
      
      override protected function draw() : void
      {
         var _loc1_:Boolean = false;
         var _loc2_:Number = NaN;
         var _loc3_:String = null;
         super.draw();
         if(isInvalid(InvalidationType.DATA))
         {
            this.hotKeysContainer.alpha = !!this._isAvailable ? Number(1) : Number(HOTKEYS_DIM_ALPHA);
         }
         if(isInvalid(InvalidationType.SIZE))
         {
            _loc1_ = crosshairType == CROSSHAIR_VIEW_ID.ARCADE;
            x = !!_loc1_ ? Number(ARCADE_POSITION_X) : Number(SNIPER_POSITION_X);
            y = !!_loc1_ ? Number(ARCADE_POSITION_Y) : Number(SNIPER_POSITION_Y);
            _loc2_ = !!_loc1_ ? Number(ARCADE_SCALE_FACTOR) : Number(SNIPER_SCALE_FACTOR);
            this.activeIcon.scaleX = this.activeIcon.scaleY = !!_loc1_ ? Number(ACTIVE_ICON_SCALE_ARCADE) : Number(ACTIVE_ICON_SCALE_SNIPER);
            scaleX = scaleY = _loc2_;
            this.updateButtonsPositions();
            this.updateButtonsState(true);
         }
         if(isInvalid(InvalidationType.STATE))
         {
            _loc3_ = this.getIconFrame();
            this.activeIcon.gotoAndStop(_loc3_);
            this.frame.gotoAndStop(_loc3_);
         }
      }
      
      override protected function getHotkeySettings() : HotkeySettings
      {
         return new HotkeySettings(new Point(HOT_KEY_START_POS_X,HOT_KEY_START_POS_Y),false,HotkeySettings.DIRECTION_FORWARD,Values.ZERO,Values.ZERO);
      }
      
      override protected function getHotKeysTarget() : DisplayObjectContainer
      {
         return this.hotKeysContainer != null ? this.hotKeysContainer.container : super.getHotKeysTarget();
      }
      
      override protected function getInitialState() : String
      {
         return MECHANICS_WIDGET_CONST.IDLE;
      }
      
      override protected function setTimer(param1:Number) : void
      {
         super.setTimer(param1);
         if(this.hotKeysContainer != null)
         {
            this.hotKeysContainer.time = param1;
         }
      }
      
      override protected function getHotKeyVisibility() : Boolean
      {
         return state == MECHANICS_WIDGET_CONST.READY && super.getHotKeyVisibility();
      }
      
      private function updateButtonsState(param1:Boolean) : void
      {
         var _loc2_:String = !!param1 ? this._targetState + INSTANTLY_POSTFIX : this._targetState;
         if(param1)
         {
            this.hotKeysContainer.gotoAndStop(_loc2_);
         }
         else
         {
            this.hotKeysContainer.gotoAndPlay(_loc2_);
         }
      }
      
      private function updateButtonsPositions() : void
      {
         var _loc1_:Boolean = false;
         _loc1_ = crosshairType == CROSSHAIR_VIEW_ID.ARCADE;
         var _loc2_:Number = !!_loc1_ ? Number(ARCADE_SCALE_FACTOR) : Number(SNIPER_SCALE_FACTOR);
         this.hotKeysContainer.scaleX = this.hotKeysContainer.scaleY = 1 / _loc2_;
      }
      
      private function getIconFrame() : String
      {
         switch(this._targetState)
         {
            case MECHANICS_WIDGET_CONST.DISABLE:
               return ICON_DISABLED_FRAME_LABEL;
            case MECHANICS_WIDGET_CONST.READY:
               return ICON_READY_FRAME_LABEL;
            case MECHANICS_WIDGET_CONST.ACTIVE:
               return ICON_ACTIVE_FRAME_LABEL;
            default:
               return ICON_IDLE_FRAME_LABEL;
         }
      }
   }
}
