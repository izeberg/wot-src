package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _51c423383c2073283d0a89bdfd13f60882b7ef2892d17c644842d401c9bdf5fc_flash_display_Sprite extends Sprite
   {
       
      
      public function _51c423383c2073283d0a89bdfd13f60882b7ef2892d17c644842d401c9bdf5fc_flash_display_Sprite()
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
