package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _6602a2fe9f1a7bbc2677824f5252663601e6ddaedabe95f22ee63aecb79ebe26_flash_display_Sprite extends Sprite
   {
       
      
      public function _6602a2fe9f1a7bbc2677824f5252663601e6ddaedabe95f22ee63aecb79ebe26_flash_display_Sprite()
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
