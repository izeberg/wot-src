package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _4383918c31fb24b6159fe483aba498057e23d57ec12324fcaa4eceb80ddf27a7_flash_display_Sprite extends Sprite
   {
       
      
      public function _4383918c31fb24b6159fe483aba498057e23d57ec12324fcaa4eceb80ddf27a7_flash_display_Sprite()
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
