package net.wg.infrastructure.base.meta
{
   import flash.events.IEventDispatcher;
   
   public interface IReplaceableStacksWidgetMeta extends IEventDispatcher
   {
       
      
      function as_setCapacity(param1:int) : void;
      
      function as_updateStacks(param1:int, param2:int, param3:Boolean) : void;
      
      function as_setValues(param1:int, param2:int, param3:Boolean, param4:Boolean, param5:Boolean, param6:Boolean) : void;
      
      function as_setNoShellsState(param1:Boolean) : void;
      
      function as_stacksCapHit() : void;
   }
}
