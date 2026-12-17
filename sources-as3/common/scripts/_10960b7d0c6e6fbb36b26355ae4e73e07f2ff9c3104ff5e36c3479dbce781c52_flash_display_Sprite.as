package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _10960b7d0c6e6fbb36b26355ae4e73e07f2ff9c3104ff5e36c3479dbce781c52_flash_display_Sprite extends Sprite
   {
       
      
      public function _10960b7d0c6e6fbb36b26355ae4e73e07f2ff9c3104ff5e36c3479dbce781c52_flash_display_Sprite()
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
