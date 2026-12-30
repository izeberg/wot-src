package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _3cbccc9112eef883638c02545570e335ef3be579d03b1a6d1ec6e3e3bc51a211_flash_display_Sprite extends Sprite
   {
       
      
      public function _3cbccc9112eef883638c02545570e335ef3be579d03b1a6d1ec6e3e3bc51a211_flash_display_Sprite()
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
