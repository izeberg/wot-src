package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _0661d35d942c27357b00203ade52b9fcbd1eda223129da2a436d488a24bbcfd6_flash_display_Sprite extends Sprite
   {
       
      
      public function _0661d35d942c27357b00203ade52b9fcbd1eda223129da2a436d488a24bbcfd6_flash_display_Sprite()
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
