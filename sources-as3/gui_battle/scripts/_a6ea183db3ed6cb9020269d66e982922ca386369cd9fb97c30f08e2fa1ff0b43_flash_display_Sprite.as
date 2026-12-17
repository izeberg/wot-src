package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _a6ea183db3ed6cb9020269d66e982922ca386369cd9fb97c30f08e2fa1ff0b43_flash_display_Sprite extends Sprite
   {
       
      
      public function _a6ea183db3ed6cb9020269d66e982922ca386369cd9fb97c30f08e2fa1ff0b43_flash_display_Sprite()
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
