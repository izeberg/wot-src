package net.wg.gui.battle.views.vehicleMarkers.statusMarkers
{
   import flash.display.MovieClip;
   import net.wg.gui.battle.views.vehicleMarkers.VehicleMarkersConstants;
   import net.wg.gui.battle.views.vehicleMarkers.events.StatusAnimationEvent;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   import org.idmedia.as3commons.util.StringUtils;
   
   public class VehicleAnimatedStatusBaseMarker extends MovieClip implements IDisposable
   {
      
      private static const LABEL_SOURCE:String = "_source";
      
      private static const STATE_SHOW:String = "show";
      
      private static const STATE_BASE:String = "base";
      
      private static const STATE_HIDE:String = "hide";
      
      private static const STATE_HIDDEN:String = "hidden";
      
      private static const HIDE_STATE_STOP_FRAME:int = 41;
      
      private static const HIDE_STATE_NEXT_PLAY_FRAME:int = 44;
      
      private static const HIDDEN_STATE_STOP_FRAME:int = 52;
       
      
      private var _atlasIconAlias:String = "";
      
      private var _atlasSrcMode:Boolean = false;
      
      private var _statusID:int = -1;
      
      private var _color:String = "";
      
      private var _isDisposed:Boolean = false;
      
      private var _isSourceVehicle:Boolean = false;
      
      private var _oneShotAnimation:Boolean = false;
      
      public function VehicleAnimatedStatusBaseMarker()
      {
         super();
         this.initialize();
         this.invalidateVisibility(false);
      }
      
      protected function initialize() : void
      {
         mouseEnabled = mouseChildren = false;
      }
      
      protected function invalidateVisibility(param1:Boolean) : void
      {
         visible = param1;
      }
      
      protected function onDispose() : void
      {
         stop();
         addFrameScript(this.hideStateStopFrame,null);
         addFrameScript(this.hiddenStateStopFrame,null);
      }
      
      public final function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this.onDispose();
         this._isDisposed = true;
      }
      
      public final function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      public function showEffectTimer(param1:Boolean, param2:Boolean, param3:Boolean = true, param4:Boolean = true) : void
      {
         this._oneShotAnimation = param2;
         this.invalidateVisibility(true);
         gotoAndPlay(!!param3 ? STATE_SHOW : STATE_BASE);
         this._isSourceVehicle = param1;
         this.updateSourceVehicle();
      }
      
      public function updateEffectTimer(param1:int, param2:Boolean, param3:Boolean = false) : void
      {
         if(!param2)
         {
            return;
         }
         if(!visible)
         {
            if(this._atlasSrcMode)
            {
               this.updateAssets();
            }
            this.invalidateVisibility(true);
            if(!param3)
            {
               gotoAndPlay(STATE_BASE);
            }
         }
         if(param3)
         {
            gotoAndPlay(STATE_SHOW);
         }
      }
      
      public function hideEffectTimer(param1:Boolean = false) : Boolean
      {
         this._oneShotAnimation = false;
         if(param1)
         {
            if(currentFrame < this.hideStateNextPlayFrame)
            {
               gotoAndPlay(this.hideStateNextPlayFrame);
               return true;
            }
         }
         else
         {
            gotoAndStop(STATE_HIDDEN);
            this.invalidateVisibility(false);
         }
         return false;
      }
      
      public function isAtlasSrcMode() : Boolean
      {
         return this._atlasSrcMode;
      }
      
      public function isVisible() : Boolean
      {
         return visible && currentFrameLabel != STATE_HIDDEN;
      }
      
      public function resetMarkerStates() : void
      {
         this._oneShotAnimation = false;
         this.invalidateVisibility(false);
         gotoAndStop(1);
      }
      
      public function setEffectColor(param1:String, param2:uint) : void
      {
         if(param1 == this._color)
         {
            return;
         }
         this._color = param1;
         this.updateColorSettings(param2);
      }
      
      public function setStatusID(param1:int) : void
      {
         this._statusID = param1;
         this._atlasIconAlias = VehicleMarkersConstants.getStatusMarkerIconNameByStatusId(param1);
         this._atlasSrcMode = !StringUtils.isEmpty(this._atlasIconAlias);
      }
      
      public function setVisibility(param1:Boolean) : void
      {
         if(visible == param1)
         {
            return;
         }
         this.invalidateVisibility(param1);
         if(param1 && currentLabel != STATE_BASE && currentLabel != STATE_HIDE)
         {
            gotoAndPlay(STATE_BASE);
         }
      }
      
      public function setupFrameEvents() : void
      {
         addFrameScript(this.hiddenStateStopFrame,this.onHiddenStateShowed);
         addFrameScript(this.hideStateStopFrame,this.evaluateOneShotAnimationFrameStates);
      }
      
      public function updateAssets() : void
      {
      }
      
      public function updateCountdownTimer(param1:Boolean, param2:Boolean) : void
      {
      }
      
      public function get atlasIconAlias() : String
      {
         return this._atlasIconAlias;
      }
      
      public function get arrowColorFrame() : String
      {
         return !!this._isSourceVehicle ? this._color + LABEL_SOURCE : this._color;
      }
      
      protected function updateColorSettings(param1:uint) : void
      {
      }
      
      protected function updateSourceVehicle() : void
      {
      }
      
      protected function onHiddenStateShowed() : void
      {
         this.invalidateVisibility(false);
         dispatchEvent(new StatusAnimationEvent(StatusAnimationEvent.EVENT_HIDDEN,this._statusID,this._oneShotAnimation));
         this._oneShotAnimation = false;
      }
      
      protected function evaluateOneShotAnimationFrameStates() : void
      {
         if(this._oneShotAnimation)
         {
            gotoAndPlay(this.hideStateNextPlayFrame);
         }
      }
      
      protected function get hideStateStopFrame() : int
      {
         return HIDE_STATE_STOP_FRAME;
      }
      
      protected function get hideStateNextPlayFrame() : int
      {
         return HIDE_STATE_NEXT_PLAY_FRAME;
      }
      
      protected function get hiddenStateStopFrame() : int
      {
         return HIDDEN_STATE_STOP_FRAME;
      }
      
      protected function get color() : String
      {
         return this._color;
      }
   }
}
