package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _63091a643af8624779297a2e8bfccc4bae0a87816622e00e8a544ac27677136d_flash_display_Sprite extends Sprite
   {
       
      
      public function _63091a643af8624779297a2e8bfccc4bae0a87816622e00e8a544ac27677136d_flash_display_Sprite()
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
