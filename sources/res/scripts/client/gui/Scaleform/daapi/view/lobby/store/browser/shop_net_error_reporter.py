import logging, urlparse, BigWorld
from helpers import dependency
from predefined_hosts import PING_STATUSES, g_preDefinedHosts
from skeletons.connection_mgr import IConnectionManager
from skeletons.gui.lobby_context import ILobbyContext
_logger = logging.getLogger(__name__)
_logger.addHandler(logging.NullHandler())
_ERR_NONE = 0
_ERR_ABORTED = -3
_IGNORED_NET_ERRORS = (
 None, _ERR_NONE, _ERR_ABORTED)
_REPORT_INTERVAL = 300

class ShopNetErrorReporter(object):

    def __init__(self):
        self.__reportTimes = {}
        self.__reportCounts = {}
        self.__pendingNetErrors = set()

    def report(self, shopUrl, method, url, errorCode):
        if errorCode in _IGNORED_NET_ERRORS:
            return
        else:
            if errorCode in self.__pendingNetErrors:
                return
            lastReportTime = self.__reportTimes.get(errorCode)
            if lastReportTime is not None and BigWorld.time() - lastReportTime < _REPORT_INTERVAL:
                return
            request = urlparse.urlsplit(url)
            if request.netloc != urlparse.urlsplit(shopUrl or '').netloc:
                return
            if not dependency.instance(ILobbyContext).getServerSettings().isShopNetErrorReportEnabled():
                return
            _logger.error('Shop backend is unreachable: %s %s://%s%s, net error: %r', method, request.scheme, request.netloc, request.path, errorCode)
            if not self.__pendingNetErrors:
                g_preDefinedHosts.onPingPerformed += self.__onPingPerformed
            self.__pendingNetErrors.add(errorCode)
            if not g_preDefinedHosts.requestPing(ignoreCooldown=True) and self.__pendingNetErrors:
                _logger.warning('Shop net errors are not reported: the game server ping can not be performed')
                self.__stopWaitingForPing()
            return

    def __onPingPerformed(self, _):
        serverUrl = dependency.instance(IConnectionManager).url
        pingStatus = g_preDefinedHosts.getHostPingData(serverUrl).status
        if pingStatus == PING_STATUSES.REQUESTED:
            return
        errorCodes = sorted(self.__pendingNetErrors)
        self.__stopWaitingForPing()
        if pingStatus == PING_STATUSES.UNDEFINED:
            _logger.info('Shop net errors %r are not reported: the game server is unreachable', errorCodes)
            return
        for errorCode in errorCodes:
            self.__reportTimes[errorCode] = BigWorld.time()
            reportCount = self.__reportCounts[errorCode] = self.__reportCounts.get(errorCode, 0) + 1
            title = ('Shop backend is unreachable, net error: {}').format(errorCode)
            if reportCount > 1:
                title = ('{}, repeat: {}').format(title, reportCount)
            BigWorld.catSendAlarm(title)

    def __stopWaitingForPing(self):
        g_preDefinedHosts.onPingPerformed -= self.__onPingPerformed
        self.__pendingNetErrors.clear()


_g_reporter = ShopNetErrorReporter()

def reportShopNetError(shopUrl, method, url, errorCode):
    _g_reporter.report(shopUrl, method, url, errorCode)