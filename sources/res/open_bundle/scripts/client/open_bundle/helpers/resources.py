from __future__ import absolute_import
import typing
from gui.impl.gen import R
from helpers import dependency
from open_bundle.gui.constants import OPEN_BUNDLE_ENTRY_POINT_NAME
from open_bundle.skeletons.open_bundle_controller import IOpenBundleController
if typing.TYPE_CHECKING:
    from typing import Iterable
    from frameworks.wulf import PyResAccessor
_TEXT_PATH_PREFIX = 'open_bundle_lobby_{}'
_IMAGES_PATH_PREFIX = 'open_bundle.gui.maps.icons.bundles.{}'
_VIDEOS_PATH_PREFIX = 'open_bundle.{}'
_DEFAULT_BUNDLE_TYPE = 'default'
_BANNER_RESOURCE_PATH = ('hangarEventBanners', 'event', OPEN_BUNDLE_ENTRY_POINT_NAME)

@dependency.replace_none_kwargs(openBundle=IOpenBundleController)
def getTextResource(bundleID, path, openBundle=None):
    bundle = openBundle.config.getBundle(bundleID)
    customResource = _getResourceFromPath(R.strings.dyn(_TEXT_PATH_PREFIX.format(bundle.type)), path)
    if customResource.isValid():
        return customResource
    return getDefaultTextResource(path)


def getDefaultTextResource(path):
    return _getResourceFromPath(R.strings.open_bundle_lobby_default, path)


@dependency.replace_none_kwargs(openBundle=IOpenBundleController)
def getBannerImagesPath(bundleID, openBundle=None):
    bundle = openBundle.config.getBundle(bundleID)
    if bundle.type:
        customImages = R.images.open_bundle.gui.maps.icons.bundles.dyn(bundle.type)
        if _getResourceFromPath(customImages, _BANNER_RESOURCE_PATH).isValid():
            return _IMAGES_PATH_PREFIX.format(bundle.type)
    return _IMAGES_PATH_PREFIX.format(_DEFAULT_BUNDLE_TYPE)


@dependency.replace_none_kwargs(openBundle=IOpenBundleController)
def getBannerVideosPath(bundleID, openBundle=None):
    bundle = openBundle.config.getBundle(bundleID)
    if bundle.type:
        customVideos = R.videos.open_bundle.dyn(bundle.type)
        if _getResourceFromPath(customVideos, _BANNER_RESOURCE_PATH).isValid():
            return _VIDEOS_PATH_PREFIX.format(bundle.type)
    return ''


def _getResourceFromPath(resource, path):
    for part in path:
        resource = resource.dyn(part)

    return resource