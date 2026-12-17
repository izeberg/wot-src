from __future__ import absolute_import
import typing
from binascii import crc32 as _crc32
from py2to3.compat.textCompat import toBytes
if typing.TYPE_CHECKING:
    from past.builtins import unicode

def crc32(value, encoding='utf-8'):
    return _crc32(toBytes(value, encoding)) & 4294967295