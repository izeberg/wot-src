package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _000b110f56fdd0e1b1d28cfb3305219e72d4505bc8660440155ca4bcc5c2d979_flash_display_Sprite extends Sprite
   {
       
      
      public function _000b110f56fdd0e1b1d28cfb3305219e72d4505bc8660440155ca4bcc5c2d979_flash_display_Sprite()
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
