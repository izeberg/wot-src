package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _7d80efbf8df3dec01c8d359cac3fe853d8bd968ca37c9f80e341ab533d37068c_flash_display_Sprite extends Sprite
   {
       
      
      public function _7d80efbf8df3dec01c8d359cac3fe853d8bd968ca37c9f80e341ab533d37068c_flash_display_Sprite()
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
