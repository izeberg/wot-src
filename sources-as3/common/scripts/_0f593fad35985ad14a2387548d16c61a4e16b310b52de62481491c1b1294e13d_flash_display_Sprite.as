package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _0f593fad35985ad14a2387548d16c61a4e16b310b52de62481491c1b1294e13d_flash_display_Sprite extends Sprite
   {
       
      
      public function _0f593fad35985ad14a2387548d16c61a4e16b310b52de62481491c1b1294e13d_flash_display_Sprite()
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
