package net.wg.gui.lobby.vehicleCompare.controls
{
   import net.wg.gui.components.popovers.VehicleSelectPopoverBase;
   
   public class VehicleCompareAddVehiclePopover extends VehicleSelectPopoverBase
   {
       
      
      public function VehicleCompareAddVehiclePopover()
      {
         super();
      }
      
      override protected function configAddButton() : void
      {
         super.configAddButton();
         addButton.useHtmlText = true;
      }
   }
}
