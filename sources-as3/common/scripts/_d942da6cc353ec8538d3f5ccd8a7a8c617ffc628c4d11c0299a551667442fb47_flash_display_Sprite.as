package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _d942da6cc353ec8538d3f5ccd8a7a8c617ffc628c4d11c0299a551667442fb47_flash_display_Sprite extends Sprite
   {
       
      
      public function _d942da6cc353ec8538d3f5ccd8a7a8c617ffc628c4d11c0299a551667442fb47_flash_display_Sprite()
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
