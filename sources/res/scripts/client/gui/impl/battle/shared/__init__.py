from __future__ import absolute_import
from gui.impl.gen import R
from gui.Scaleform.framework import ComponentSettings, ScopeTemplates
from .camera.state_presenter import CameraStatePresenter
from .clip.auto_loader_clip_presenter import AutoLoaderClipPresenter
from .clip.cassette_clip_presenter import CassetteClipPresenter
from .clip.controllable_reload_presenter import ControllableReloadPresenter
from .clip.extra_shot_clip_presenter import ExtraShotClipPresenter
from .clip.shell_calibration_clip_presenter import ShellCalibrationClipPresenter
from .clip.unlimited_clip_presenter import UnlimitedClipPresenter
from .crosshair.state_presenter import CrosshairStatePresenter
from .hud_state.presenter import HudStatePresenter
from .player.presenter import PlayerPresenter
from .vehicle.gun_state_presenter import GunStatePresenter
from .vehicle.state_presenter import VehicleStatePresenter
from .vehicle_mechanics.widgets_presenter import VehicleMechanicsWidgetsPresenter
from .vehicle_mechanics.menacing_gaze.menacing_gaze_ability_presenter import MenacingGazeAbilityPresenter
from .vehicle_mechanics.menacing_gaze.menacing_gaze_progress_presenter import MenacingGazeProgressPresenter

def getContextMenuHandlers():
    return ()


def getViewSettings():
    return (
     ComponentSettings(R.aliases.battle.shared.vehicle_mechanics(), VehicleMechanicsWidgetsPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.crosshair_state(), CrosshairStatePresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.gun_state(), GunStatePresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.hud_state(), HudStatePresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.player(), PlayerPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.vehicle_state(), VehicleStatePresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.camera_state(), CameraStatePresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.clip.shell_calibration(), ShellCalibrationClipPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.vehicle_mechanics.menacing_gaze.ability(), MenacingGazeAbilityPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.vehicle_mechanics.menacing_gaze.progress(), MenacingGazeProgressPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.clip.cassette(), CassetteClipPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.clip.auto_loader(), AutoLoaderClipPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.clip.extra_shot(), ExtraShotClipPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.clip.controllable_reload(), ControllableReloadPresenter, ScopeTemplates.DEFAULT_SCOPE),
     ComponentSettings(R.aliases.battle.shared.clip.unlimited(), UnlimitedClipPresenter, ScopeTemplates.DEFAULT_SCOPE))


def getBusinessHandlers():
    return ()