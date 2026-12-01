package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _511d3dbd05a8432c642852706f6de814da9fd885831ac59ca19836cb41d22293_flash_display_Sprite extends Sprite
   {
       
      
      public function _511d3dbd05a8432c642852706f6de814da9fd885831ac59ca19836cb41d22293_flash_display_Sprite()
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
