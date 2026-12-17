package
{
   import flash.display.Sprite;
   import flash.system.Security;
   
   [ExcludeClass]
   public class _49e3661461e8e4bb701032f9fb4c12acfa4875805855f7977f52fbef0803df8f_flash_display_Sprite extends Sprite
   {
       
      
      public function _49e3661461e8e4bb701032f9fb4c12acfa4875805855f7977f52fbef0803df8f_flash_display_Sprite()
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
