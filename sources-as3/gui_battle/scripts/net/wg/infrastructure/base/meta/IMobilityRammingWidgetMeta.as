package net.wg.infrastructure.base.meta
{
   import flash.events.IEventDispatcher;
   
   public interface IMobilityRammingWidgetMeta extends IEventDispatcher
   {
       
      
      function as_setProgress(param1:Number, param2:Boolean) : void;
      
      function as_setAvailable(param1:Boolean) : void;
   }
}
