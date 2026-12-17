from __future__ import absolute_import
import typing, CGF, Vehicular
from GenericComponents import COMPOSITION_ROOT_SLOT_NAME
from cgf_events import gun_events
from cgf_modules.variable_components import VariableStorageComponent
from cgf_script.registration import registerComponent
from vehicle_appearance.component import VehicleAppearanceComponent
from vehicle_systems.components.highlighter import Highlighter, HIGHLIGHT_CUSTOM_ID
from vehicle_systems.components.vehicle_variable_storage import VehicleCompositionRootVars
if typing.TYPE_CHECKING:
    from vehicle_appearance.common_tank_appearance import CommonTankAppearance
BLINK_DURATION = 0.1
BLINK_PAUSE = 0.1
_BLINK_STEPS = (
 (
  BLINK_DURATION, True),
 (
  BLINK_DURATION + BLINK_PAUSE, False),
 (
  BLINK_DURATION * 2 + BLINK_PAUSE, True))

@registerComponent
class MenacingGazeMarkBlink(object):
    domain = CGF.Domain.Client
    userVisible = False
    vseVisible = False

    def __init__(self, startTime):
        self.startTime = startTime
        self.step = 0


class MenacingGazeMarkHighlightSystem(CGF.System):
    RequestActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRo(Vehicular.CustomHighlightRequestComponent), CGF.Rw(Highlighter), CGF.Ro(VariableStorageComponent), CGF.Ro(VehicleAppearanceComponent))
    RequestDeactivated = CGF.DeactivateReaction(CGF.ReactRo(Vehicular.CustomHighlightRequestComponent), CGF.OptRw(Highlighter))
    RequestRemoved = CGF.RemoveReaction(CGF.ReactRo(Vehicular.CustomHighlightRequestComponent), CGF.OptRw(Highlighter))
    HighlighterActivated = CGF.ActivateReaction(CGF.ReactRw(Highlighter), CGF.Ro(Vehicular.CustomHighlightRequestComponent))
    Blinking = CGF.IterateReaction(CGF.ActiveOnly, CGF.GameObject, CGF.Rw(MenacingGazeMarkBlink), CGF.OptRw(Highlighter))
    Reactions = CGF.Reactions(RequestDeactivated, RequestRemoved, RequestActivated, HighlighterActivated, Blinking)

    def update(self):
        for _, highlighter in self.reaction(self.RequestDeactivated):
            self.__outline(highlighter, False, False)

        for _, highlighter in self.reaction(self.RequestRemoved):
            self.__outline(highlighter, False, False)

        for go, _, highlighter, storage, appearanceComponent in self.reaction(self.RequestActivated):
            blink = self.__takeBlinkRequest(go, storage, appearanceComponent.appearance)
            self.__outline(highlighter, True, blink)
            if blink:
                self.__startBlink(go)

        for highlighter, _ in self.reaction(self.HighlighterActivated):
            self.__outline(highlighter, True, False)

        for go, blink, highlighter in self.reaction(self.Blinking):
            if highlighter is None or not highlighter.isCustomOn:
                go.removeComponent(MenacingGazeMarkBlink)
                continue
            self.__stepBlink(go, blink, highlighter)

        return

    def __startBlink(self, go):
        queue = CGF.CommandQueue(go.spaceID)
        queue.removeComponent(go, MenacingGazeMarkBlink)
        queue.createComponent(go, MenacingGazeMarkBlink, self.clock.gameTime)

    def __stepBlink(self, go, blink, highlighter):
        elapsed = self.clock.gameTime - blink.startTime
        step = blink.step
        while step < len(_BLINK_STEPS) and elapsed >= _BLINK_STEPS[step][0]:
            step += 1

        if step >= len(_BLINK_STEPS):
            self.__outline(highlighter, True, False)
            go.removeComponent(MenacingGazeMarkBlink)
            return
        if step != blink.step:
            blink.step = step
            self.__outline(highlighter, True, _BLINK_STEPS[step][1])

    @staticmethod
    def __takeBlinkRequest(go, storage, appearance):
        blinkVar = VehicleCompositionRootVars.MENACING_GAZE_MARK_BLINK.value
        if not storage.getVarVal(blinkVar):
            return False
        gun_events.postVehicularVariablesChangedEvent(go.spaceID, appearance.id, COMPOSITION_ROOT_SLOT_NAME, {blinkVar: False})
        return True

    @staticmethod
    def __outline(highlighter, enable, priority):
        if highlighter is None:
            return
        else:
            highlighter.highlight(enable, colorIdx=HIGHLIGHT_CUSTOM_ID, customPriority=priority)
            return