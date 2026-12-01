package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _24e42a124bf4a43b3bd0159a4328e8e023cd72244ba67dfba6e9a9acf14315ac_flash_display_Sprite extends Sprite
   {
       
      
      public function _24e42a124bf4a43b3bd0159a4328e8e023cd72244ba67dfba6e9a9acf14315ac_flash_display_Sprite()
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
