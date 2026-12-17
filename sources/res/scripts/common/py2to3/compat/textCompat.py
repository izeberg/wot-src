from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from past.builtins import unicode

def toBytes(value, encoding='utf-8'):
    if isinstance(value, bytes):
        return value
    return value.encode(encoding)