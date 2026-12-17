package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _b8d963bc2416d41a882b90991621cd0f020e0112216801974f3655787415cca6_flash_display_Sprite extends Sprite
   {
       
      
      public function _b8d963bc2416d41a882b90991621cd0f020e0112216801974f3655787415cca6_flash_display_Sprite()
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
