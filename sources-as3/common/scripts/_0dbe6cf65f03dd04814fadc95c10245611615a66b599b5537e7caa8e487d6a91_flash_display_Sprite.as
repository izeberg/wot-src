package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _0dbe6cf65f03dd04814fadc95c10245611615a66b599b5537e7caa8e487d6a91_flash_display_Sprite extends Sprite
   {
       
      
      public function _0dbe6cf65f03dd04814fadc95c10245611615a66b599b5537e7caa8e487d6a91_flash_display_Sprite()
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
