from __future__ import absolute_import
import CGF, Math
from functools import partial
from GenericComponents import DecalComponent
from cgf_script.registration import ComponentProperty, registerComponent
from vehicle_systems.model_assembler import loadAppearancePrefab
from vehicle_systems.vehicle_composition import findParentVehicleAppearance
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import List

@registerComponent
class SerialNumberSwitcher(object):
    editorTitle = 'Serial Number Switcher'
    domain = CGF.Domain.Client
    lamp3digits = ComponentProperty(type=CGF.PropertyType.String, editorName='3 digits', annotations={'path': '*.prefab'})
    lamp4digits = ComponentProperty(type=CGF.PropertyType.String, editorName='4 digits', annotations={'path': '*.prefab'})
    lamp5digits = ComponentProperty(type=CGF.PropertyType.String, editorName='5 digits', annotations={'path': '*.prefab'})

    def getPrefabPath(self, counterValue):
        return _selectPrefabByLength(self, counterValue)


@registerComponent
class SerialNumberAttachmentSwitcher(object):
    editorTitle = 'Serial Number Attachment Switcher'
    domain = CGF.Domain.ClientEditor
    lamp3digits = ComponentProperty(type=CGF.PropertyType.String, editorName='3 digits', annotations={'path': '*.prefab'})
    lamp4digits = ComponentProperty(type=CGF.PropertyType.String, editorName='4 digits', annotations={'path': '*.prefab'})
    lamp5digits = ComponentProperty(type=CGF.PropertyType.String, editorName='5 digits', annotations={'path': '*.prefab'})

    def getPrefabPath(self, counterValue):
        return _selectPrefabByLength(self, counterValue)


def _selectPrefabByLength(switcher, counterValue):
    length = len(counterValue)
    if length > 4:
        return switcher.lamp5digits
    if length > 3:
        return switcher.lamp4digits
    return switcher.lamp3digits


@registerComponent
class SerialNumberComponent(object):
    editorTitle = 'Serial Number'
    domain = CGF.Domain.Client
    counterValue = ComponentProperty(type=CGF.PropertyType.String, editorName='Counter Value', value='00000')
    splitNumber = ComponentProperty(type=CGF.PropertyType.Bool, editorName='Split number', value=False)
    decalComponent = ComponentProperty(type=CGF.PropertyType.Link, editorName='DecalLink', value=DecalComponent)
    decalCount = ComponentProperty(type=CGF.PropertyType.Int, editorName='Decal count', value=1)


class SerialNumberComponentSystem(CGF.System):
    DEFAULT_NUMBER = '00000'
    ATTACHMENT_DEFAULT_NUMBER = '000'
    SwitcherActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRw(SerialNumberSwitcher))
    AttachmentSwitcherActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRw(SerialNumberAttachmentSwitcher))
    NumberActivated = CGF.ActivateReaction(CGF.GameObject, CGF.ReactRw(SerialNumberComponent))
    DecalAccess = CGF.AccessReaction(CGF.Rw(DecalComponent))
    Reactions = CGF.Reactions(SwitcherActivated, AttachmentSwitcherActivated, NumberActivated, DecalAccess)

    def update(self):
        decalAccess = self.reaction(self.DecalAccess)
        for go, switcher in self.reaction(self.SwitcherActivated):
            appearance = findParentVehicleAppearance(go)
            if appearance is not None:
                counterValue = self.__getSerialNumberValue(appearance)
                prefabPath = switcher.getPrefabPath(counterValue)
                loadAppearancePrefab(prefabPath, appearance, partial(self.__onLoaded, counterValue))

        for go, switcher in self.reaction(self.AttachmentSwitcherActivated):
            if CGF.findHierarchySingleton(self.spaceID).getDirectChildren(go):
                continue
            appearance = findParentVehicleAppearance(go)
            if appearance is not None:
                counterValue = self.__getCounterValue(appearance, go)
                prefabPath = switcher.getPrefabPath(counterValue)
                CGF.loadAndCreatePrefabWithParent(prefabPath, go, Math.Vector3(0, 0, 0))

        for go, number in self.reaction(self.NumberActivated):
            appearance = findParentVehicleAppearance(go)
            counterValue = self.__getCounterValue(appearance, go)
            if number.decalComponent:
                if number.splitNumber:
                    for i, value in enumerate(counterValue):
                        decalAccess.find(number.decalComponent).setCounterStickerValue(i, value)

                else:
                    for i in range(number.decalCount):
                        decalAccess.find(number.decalComponent).setCounterStickerValue(i, counterValue)

        return

    def __onLoaded(self, counterValue, root, _, queue):
        if queue.hasComponent(root, SerialNumberComponent):
            serialNumber = queue.component(root, SerialNumberComponent)
            if serialNumber:
                serialNumber.counterValue = counterValue

    def __getSerialNumberValue(self, appearance):
        counterValue = str()
        if appearance is not None:
            counterValue = appearance.outfit.serialNumber
        if counterValue:
            return counterValue
        else:
            return self.DEFAULT_NUMBER

    def __getCounterValue(self, appearance, gameObject):
        attachment = self.__getAttachment(appearance, gameObject)
        if attachment is not None:
            return attachment.serialNumber.zfill(len(self.ATTACHMENT_DEFAULT_NUMBER))
        else:
            return self.__getSerialNumberValue(appearance)

    def __getAttachment(self, appearance, gameObject):
        if appearance is None:
            return
        else:
            hierarchy = CGF.findHierarchySingleton(self.spaceID)
            bySlotName = {attachment.slotName:attachment for attachment in appearance.attachments}
            go = gameObject
            while go.valid:
                attachment = bySlotName.get(go.name)
                if attachment is not None:
                    return attachment
                if not hierarchy.hasParent(go):
                    break
                go = hierarchy.getParent(go)

            return