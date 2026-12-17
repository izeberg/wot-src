from __future__ import absolute_import
import typing, CGF, GenericComponents, Math
if typing.TYPE_CHECKING:
    from GenericComponents import DynamicModelComponent
GLOW_EFFECT_VARIANT = '_custom_emission'

def findVehicleModel(vehicle):
    appearance = getattr(vehicle, 'appearance', None)
    if appearance is None or appearance.compoundModel is None:
        return
    gameObject = getattr(appearance, 'gameObject', None)
    if gameObject is None or not gameObject.valid:
        return
    model = gameObject.findWrite(GenericComponents.DynamicModelComponent)
    if model is None:
        model = CGF.ComponentLink(gameObject, GenericComponents.DynamicModelComponent)
    return model or None


def setGlowShaders(vehicle, suffix=GLOW_EFFECT_VARIANT):
    for fashion in vehicle.appearance.fashions:
        if fashion is not None:
            fashion.setEffectVariant(suffix)

    return


def writeGlowParams(model, params):
    for name, value in params.items():
        if isinstance(value, tuple) and len(value) == 4:
            model.setMaterialParameterVector4(name, Math.Vector4(*value))
        elif isinstance(value, tuple):
            model.setMaterialParameterVector3(name, Math.Vector3(*value))
        else:
            model.setMaterialParameterFloat(name, float(value))