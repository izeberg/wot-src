package net.wg.gui.battle.views.widgetsPanel.hpRecovery
{
   import flash.display.Sprite;
   import flash.text.TextField;
   import net.wg.infrastructure.interfaces.entity.IDisposable;
   
   public class HpRecoveryUseCountIndicator extends Sprite implements IDisposable
   {
      
      private static const USE_COUNT_PREFIX:String = "×";
       
      
      public var countTF:TextField;
      
      private var _isDisposed:Boolean = false;
      
      public function HpRecoveryUseCountIndicator()
      {
         super();
      }
      
      protected function onDispose() : void
      {
         this.countTF = null;
      }
      
      public final function isDisposed() : Boolean
      {
         return this._isDisposed;
      }
      
      public final function dispose() : void
      {
         if(this._isDisposed)
         {
            return;
         }
         this.onDispose();
         this._isDisposed = true;
      }
      
      public function set useCount(param1:int) : void
      {
         this.countTF.text = USE_COUNT_PREFIX + param1.toString();
      }
   }
}
