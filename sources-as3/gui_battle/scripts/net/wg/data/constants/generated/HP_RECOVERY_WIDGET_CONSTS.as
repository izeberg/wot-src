package net.wg.data.constants.generated
{
   public class HP_RECOVERY_WIDGET_CONSTS
   {
      
      public static const DEPLOY:String = "deploy";
      
      public static const IDLE:String = "idle";
      
      public static const IDLE_SUCCESS:String = "idle_success";
      
      public static const IDLE_CANCELLED:String = "idle_cancelled";
      
      public static const IDLE_INTERRUPTED:String = "idle_interrupted";
      
      public static const COOLDOWN:String = "cooldown";
      
      public static const COOLDOWN_SUCCESS:String = "cooldown_success";
      
      public static const COOLDOWN_CANCELLED:String = "cooldown_cancelled";
      
      public static const COOLDOWN_INTERRUPTED:String = "cooldown_interrupted";
      
      public static const READY:String = "ready";
      
      public static const ACTIVE:String = "active";
      
      public static const DISABLED:String = "disabled";
      
      public static const IDLE_STATE_GROUP:Array = [IDLE,IDLE_SUCCESS,IDLE_CANCELLED,IDLE_INTERRUPTED];
      
      public static const COOLDOWN_STATE_GROUP:Array = [COOLDOWN,COOLDOWN_SUCCESS,COOLDOWN_CANCELLED,COOLDOWN_INTERRUPTED];
      
      public static const HP_RECOVERY_WIDGET_STATES:Array = [DEPLOY,IDLE,IDLE_SUCCESS,IDLE_CANCELLED,IDLE_INTERRUPTED,COOLDOWN,COOLDOWN_SUCCESS,COOLDOWN_CANCELLED,COOLDOWN_INTERRUPTED,READY,ACTIVE,DISABLED];
       
      
      public function HP_RECOVERY_WIDGET_CONSTS()
      {
         super();
      }
   }
}
