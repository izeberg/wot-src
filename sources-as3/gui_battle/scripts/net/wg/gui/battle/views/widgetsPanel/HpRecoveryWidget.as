package net.wg.gui.battle.views.widgetsPanel
{
   import flash.display.MovieClip;
   import net.wg.data.constants.InvalidationType;
   import net.wg.data.constants.Time;
   import net.wg.data.constants.generated.HP_RECOVERY_WIDGET_CONSTS;
   import net.wg.data.constants.generated.MECHANIC_WIDGET_HOTKEY_CONST;
   import net.wg.gui.battle.views.widgetsPanel.hpRecovery.HpRecoveryIconAnimation;
   import net.wg.gui.battle.views.widgetsPanel.hpRecovery.HpRecoveryUseCountIndicator;
   import net.wg.infrastructure.base.meta.IHpRecoveryWidgetMeta;
   import net.wg.infrastructure.base.meta.impl.HpRecoveryWidgetMeta;
   
   public class HpRecoveryWidget extends HpRecoveryWidgetMeta implements IHpRecoveryWidgetMeta
   {
      
      private static const PROGRESSION_MAX_FRAME:int = 100;
      
      private static const HOT_KEY_ACTIVATION_DURATION:Number = 200;
      
      private static const INSTANT_TRANSITION_STATES:Array = [HP_RECOVERY_WIDGET_CONSTS.DISABLED];
       
      
      public var useCountIndicator:HpRecoveryUseCountIndicator;
      
      public var readyIconAnim:HpRecoveryIconAnimation;
      
      public var progressBar:MovieClip;
      
      private var _isHotKeyAvailable:Boolean = true;
      
      public function HpRecoveryWidget()
      {
         super();
      }
      
      override protected function draw() : void
      {
         super.draw();
         if(isInvalid(InvalidationType.STATE))
         {
            if(this.state == HP_RECOVERY_WIDGET_CONSTS.READY || this.state == HP_RECOVERY_WIDGET_CONSTS.ACTIVE)
            {
               showKeys();
            }
            else
            {
               hideKeys();
            }
         }
         if((this.state == HP_RECOVERY_WIDGET_CONSTS.READY || this.state == HP_RECOVERY_WIDGET_CONSTS.ACTIVE) && isInvalid(InvalidationType.STATE | InvalidationType.DATA))
         {
            setKeysState(!!this._isHotKeyAvailable ? MECHANIC_WIDGET_HOTKEY_CONST.NORMAL : MECHANIC_WIDGET_HOTKEY_CONST.INACTIVE);
         }
      }
      
      override protected function onDispose() : void
      {
         this.useCountIndicator.dispose();
         this.useCountIndicator = null;
         this.readyIconAnim.dispose();
         this.readyIconAnim = null;
         this.progressBar = null;
         super.onDispose();
      }
      
      override protected function get state() : String
      {
         if(HP_RECOVERY_WIDGET_CONSTS.IDLE_STATE_GROUP.indexOf(super.state) >= 0)
         {
            return HP_RECOVERY_WIDGET_CONSTS.IDLE;
         }
         if(HP_RECOVERY_WIDGET_CONSTS.COOLDOWN_STATE_GROUP.indexOf(super.state) >= 0)
         {
            return HP_RECOVERY_WIDGET_CONSTS.COOLDOWN;
         }
         return super.state;
      }
      
      override protected function getInitialState() : String
      {
         return HP_RECOVERY_WIDGET_CONSTS.DEPLOY;
      }
      
      override protected function getInstantTransitionStates() : Array
      {
         return INSTANT_TRANSITION_STATES;
      }
      
      override public function as_setState(param1:String, param2:Boolean) : void
      {
         if(targetLabel != null && (this.state == HP_RECOVERY_WIDGET_CONSTS.IDLE && HP_RECOVERY_WIDGET_CONSTS.IDLE_STATE_GROUP.indexOf(param1) >= 0 || this.state == HP_RECOVERY_WIDGET_CONSTS.COOLDOWN && HP_RECOVERY_WIDGET_CONSTS.COOLDOWN_STATE_GROUP.indexOf(param1) >= 0))
         {
            return;
         }
         super.as_setState(param1,param2);
      }
      
      public function as_setCommand(param1:String, param2:String, param3:Number) : void
      {
         switch(param1)
         {
            case MECHANIC_WIDGET_HOTKEY_CONST.PREPARING:
               onKeyPress(param2,param3 * Time.MILLISECOND_IN_SECOND);
               if(this._isHotKeyAvailable)
               {
                  this.readyIconAnim.onPress(param3);
               }
               break;
            case MECHANIC_WIDGET_HOTKEY_CONST.CANCELLED:
               onKeyRelease(param2);
               this.readyIconAnim.onRelease();
               break;
            case MECHANIC_WIDGET_HOTKEY_CONST.COMMAND_ACTIVATE:
               onActivateKey(param2,HOT_KEY_ACTIVATION_DURATION,true);
               this.readyIconAnim.onRelease();
               break;
            case MECHANIC_WIDGET_HOTKEY_CONST.COMMAND_DEACTIVATE:
               onActivateKey(param2,HOT_KEY_ACTIVATION_DURATION,false);
               this.readyIconAnim.onRelease();
         }
      }
      
      public function as_setUseCount(param1:int) : void
      {
         this.useCountIndicator.useCount = param1;
      }
      
      public function as_setProgress(param1:Number) : void
      {
         if(this.progressBar)
         {
            this.progressBar.gotoAndStop(PROGRESSION_MAX_FRAME * param1);
         }
      }
      
      public function as_setHotKeyState(param1:Boolean) : void
      {
         if(param1 == this._isHotKeyAvailable)
         {
            return;
         }
         this._isHotKeyAvailable = param1;
         setKeyAvailability(param1);
         invalidateData();
      }
   }
}
