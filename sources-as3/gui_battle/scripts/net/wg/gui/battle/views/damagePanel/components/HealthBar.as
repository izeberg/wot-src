package net.wg.gui.battle.views.damagePanel.components
{
   import flash.display.MovieClip;
   import flash.display.Sprite;
   import net.wg.data.constants.InvalidationType;
   import net.wg.gui.battle.components.BattleUIComponent;
   
   public class HealthBar extends BattleUIComponent
   {
      
      private static const FULL_HEALTH_BAR_WIDTH:int = 220;
      
      private static const MAX_HEALTH_PERCENT:Number = 100;
       
      
      public var progressMC:Sprite;
      
      public var deltaMask:Sprite;
      
      public var deltaMC:MovieClip;
      
      private var _delta:int = 0;
      
      private var _progress:int = 0;
      
      public function HealthBar()
      {
         super();
      }
      
      override protected function draw() : void
      {
         var _loc1_:int = 0;
         var _loc2_:int = 0;
         super.draw();
         if(isInvalid(InvalidationType.DATA))
         {
            _loc1_ = 1 + this._progress / MAX_HEALTH_PERCENT * (totalFrames - 1);
            gotoAndStop(_loc1_);
            _loc2_ = Math.max(-this._progress,Math.min(MAX_HEALTH_PERCENT - this._progress,this._delta));
            this.deltaMC.visible = this.deltaMask.visible = _loc2_ != 0;
            if(this.deltaMC.visible)
            {
               this.deltaMask.x = this.progressMC.x + this.progressMC.width | 0;
               this.deltaMask.width = _loc2_ / MAX_HEALTH_PERCENT * FULL_HEALTH_BAR_WIDTH;
            }
         }
      }
      
      override protected function onDispose() : void
      {
         this.progressMC = null;
         this.deltaMask = null;
         this.deltaMC = null;
         super.onDispose();
      }
      
      public function set progress(param1:int) : void
      {
         if(param1 == this._progress)
         {
            return;
         }
         this._progress = param1;
         invalidateData();
      }
      
      public function set delta(param1:int) : void
      {
         if(param1 == this._delta)
         {
            return;
         }
         this._delta = param1;
         invalidateData();
      }
   }
}
