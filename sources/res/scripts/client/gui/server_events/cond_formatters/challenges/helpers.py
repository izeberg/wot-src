from __future__ import absolute_import
import logging
from gui.impl import backport
from gui.server_events.cond_formatters import FORMATTER_IDS, FormattableField
from gui.server_events.cond_formatters.challenges.constants import DEFAULT_CONDITION_TITLE_TEXT_RES, DEFAULT_CONDITION_TEXT_RES
_logger = logging.getLogger(__name__)
_FRACTIONAL_PLURAL_NUMBER = 2

def _createText(textRes, defaultRes, pluralNumber=None, **kwargs):
    if not textRes.exists():
        return backport.text(defaultRes())
    return getText(textRes(), pluralNumber, **kwargs)


def getText(resId, pluralNumber=None, **kwargs):
    if pluralNumber is None:
        return backport.text(resId, **kwargs)
    else:
        return backport.ntext(resId, pluralNumber, **kwargs)


def getPluralNumber(condition):
    value = condition.relationValue
    if value is None:
        return
    else:
        if value != int(value):
            return _FRACTIONAL_PLURAL_NUMBER
        return int(value)


def packDescriptionField(textRes, pluralNumber=None, **kwargs):
    return FormattableField(FORMATTER_IDS.DESCRIPTION, (
     _createText(textRes, DEFAULT_CONDITION_TEXT_RES, pluralNumber, **kwargs),))


def packTitleField(textRes, **kwargs):
    return FormattableField(FORMATTER_IDS.SIMPLE_TITLE, (
     _createText(textRes, DEFAULT_CONDITION_TITLE_TEXT_RES, **kwargs),))


def getRelationValue(condition):
    if condition.relationValue is not None:
        return backport.getNiceNumberFormat(condition.relationValue)
    else:
        _logger.error('Undefined relation value for condition: %s', condition.getData())
        return -1