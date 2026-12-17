package net.wg.gui.components.crosshairPanel
{
   import flash.geom.Point;
   import flash.text.TextField;
   import net.wg.data.constants.generated.CROSSHAIR_CONSTANTS;
   import net.wg.utils.StageSizeBoundaries;
   
   public class CrosshairSniper extends CrosshairWithCassette
   {
      
      private static const CASSETE_POSITION_DIAGONAL:int = -2;
      
      private static const CASSETE_POSITION_HORIZONTAL:int = 8;
      
      private static const CASSETE_POSITION_RADIAL:int = -2;
      
      private static const CASSETE_POSITION_DASHED:int = -2;
      
      private static const RELOAD_TIME_BLINK_Y_DIAGONAL:int = 7;
      
      private static const RELOAD_TIME_BLINK_Y_HORIZONTAL:int = 39;
      
      private static const RELOAD_TIME_BLINK_Y_RADIAL:int = 11;
      
      private static const RELOAD_TIME_BLINK_Y_DASHED:int = 39;
      
      private static const RELOAD_TIME_BLINK_Y_SIEGE:int = 25;
      
      private static const RELOAD_TIME_BLINK_Y_PILLBOX:int = 25;
      
      private static const SIEGE_NET_SCALE_SMALL:Number = 0.72;
      
      private static const SIEGE_NET_SCALE_NORMAL:Number = 1;
      
      private static const ZOOM_INDICATOR_ALT_POSITION:Point = new Point(240,20);
      
      private static const ZOOM_INDICATOR_ALT_POSITIONS_BY_NET_TYPE:Array = [ZOOM_INDICATOR_ALT_POSITION,ZOOM_INDICATOR_ALT_POSITION,ZOOM_INDICATOR_ALT_POSITION,ZOOM_INDICATOR_ALT_POSITION,ZOOM_INDICATOR_ALT_POSITION,ZOOM_INDICATOR_ALT_POSITION,ZOOM_INDICATOR_ALT_POSITION,new Point(390,-12)];
      
      private static const ZOOM_INDICATOR_REPLACEABLE_STACKS_X:int = 400;
       
      
      public var zoomTF:TextField = null;
      
      private var _zoomIndicatorAlphaValue:Number = 1;
      
      private var _zoomStr:String = "";
      
      private var _zoomIndicatorDefaultX:int = 0;
      
      private var _zoomIndicatorDefaultY:int = 0;
      
      private var _isUseAltZoomPosition:Boolean = false;
      
      public function CrosshairSniper()
      {
         super();
         this._zoomIndicatorDefaultX = this.zoomTF.x;
         this._zoomIndicatorDefaultY = this.zoomTF.y;
      }
      
      override public function setComponentsAlpha(param1:Number, param2:Number, param3:Number, param4:Number, param5:Number, param6:Number, param7:Number) : void
      {
         this._zoomIndicatorAlphaValue = param7;
         super.setComponentsAlpha(param1,param2,param3,param4,param5,param6,param7);
         this.zoomTF.alpha = this._zoomIndicatorAlphaValue;
      }
      
      override public function setNetType(param1:Number) : void
      {
         if(this.netType == param1)
         {
            return;
         }
         super.setNetType(param1);
         this._zoomIndicatorDefaultX = this.zoomTF.x;
         this._zoomIndicatorDefaultY = this.zoomTF.y;
         this.updateZoomPosition();
         this.zoomTF.text = this._zoomStr;
         this.zoomTF.alpha = this._zoomIndicatorAlphaValue;
      }
      
      override public function setZoom(param1:String) : void
      {
         if(this._zoomStr == param1)
         {
            return;
         }
         this._zoomStr = param1;
         this.zoomTF.text = this._zoomStr;
      }
      
      override protected function onDispose() : void
      {
         this.zoomTF = null;
         super.onDispose();
      }
      
      override protected function getCassettePositions() : Array
      {
         return [CASSETE_POSITION_DIAGONAL,CASSETE_POSITION_HORIZONTAL,CASSETE_POSITION_RADIAL,CASSETE_POSITION_DASHED];
      }
      
      override protected function getReloadTimeBlinkYPos() : Array
      {
         return [RELOAD_TIME_BLINK_Y_DIAGONAL,RELOAD_TIME_BLINK_Y_HORIZONTAL,RELOAD_TIME_BLINK_Y_RADIAL,RELOAD_TIME_BLINK_Y_DASHED,RELOAD_TIME_BLINK_Y_SIEGE,RELOAD_TIME_BLINK_Y_PILLBOX];
      }
      
      override protected function getSiegeNetScale(param1:Number, param2:Number) : Number
      {
         if(param1 < StageSizeBoundaries.WIDTH_1920)
         {
            return SIEGE_NET_SCALE_SMALL;
         }
         return SIEGE_NET_SCALE_NORMAL;
      }
      
      private function updateZoomPosition() : void
      {
         var _loc1_:Point = null;
         if(this._isUseAltZoomPosition)
         {
            if(_altZoomPositionId == CROSSHAIR_CONSTANTS.ALT_ZOOM_POSITION_REPLACEABLE_STACKS)
            {
               this.zoomTF.x = ZOOM_INDICATOR_REPLACEABLE_STACKS_X;
               this.zoomTF.y = this._zoomIndicatorDefaultY;
            }
            else
            {
               _loc1_ = ZOOM_INDICATOR_ALT_POSITIONS_BY_NET_TYPE[netType];
               if(ZOOM_INDICATOR_ALT_POSITIONS_BY_NET_TYPE.indexOf(netType) != -1)
               {
                  _loc1_ = ZOOM_INDICATOR_ALT_POSITION;
               }
               this.zoomTF.x = _loc1_.x;
               this.zoomTF.y = _loc1_.y;
            }
         }
         else
         {
            this.zoomTF.x = this._zoomIndicatorDefaultX;
            this.zoomTF.y = this._zoomIndicatorDefaultY;
         }
      }
      
      override public function set isUseAlternateZoomPosition(param1:Boolean) : void
      {
         this._isUseAltZoomPosition = param1;
         this.updateZoomPosition();
      }
   }
}
