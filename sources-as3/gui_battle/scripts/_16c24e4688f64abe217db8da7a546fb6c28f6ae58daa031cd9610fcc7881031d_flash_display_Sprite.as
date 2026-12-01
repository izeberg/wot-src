package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _16c24e4688f64abe217db8da7a546fb6c28f6ae58daa031cd9610fcc7881031d_flash_display_Sprite extends Sprite
   {
       
      
      public function _16c24e4688f64abe217db8da7a546fb6c28f6ae58daa031cd9610fcc7881031d_flash_display_Sprite()
      {
         super();
      }
      
      public function allowDomainInRSL(... rest) : void
      {
         Security.allowDomain.apply(null,rest);
      }
      
      public function allowInsecureDomainInRSL(... rest) : void
      {
         Security.allowInsecureDomain.apply(null,rest);
      }
   }
}
