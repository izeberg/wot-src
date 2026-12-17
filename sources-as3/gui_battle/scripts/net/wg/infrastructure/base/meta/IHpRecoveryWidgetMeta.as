package net.wg.infrastructure.base.meta
{
   import flash.events.IEventDispatcher;
   
   public interface IHpRecoveryWidgetMeta extends IEventDispatcher
   {
       
      
      function as_setCommand(param1:String, param2:String, param3:Number) : void;
      
      function as_setUseCount(param1:int) : void;
      
      function as_setProgress(param1:Number) : void;
      
      function as_setHotKeyState(param1:Boolean) : void;
   }
}
