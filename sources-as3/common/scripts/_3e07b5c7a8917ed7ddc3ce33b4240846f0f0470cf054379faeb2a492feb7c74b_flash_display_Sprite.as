package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _3e07b5c7a8917ed7ddc3ce33b4240846f0f0470cf054379faeb2a492feb7c74b_flash_display_Sprite extends Sprite
   {
       
      
      public function _3e07b5c7a8917ed7ddc3ce33b4240846f0f0470cf054379faeb2a492feb7c74b_flash_display_Sprite()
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
