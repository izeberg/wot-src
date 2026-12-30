package net.wg.gui.components.containers
{
   public class MarkersManagedContainer extends ManagedContainer
   {
       
      
      public function MarkersManagedContainer(param1:String)
      {
         super(param1);
         _manageFocus = false;
         mouseChildren = false;
         tabChildren = false;
      }
   }
}
