from enum import Enum

class ShopOnOpenState(Enum):
    AVAILABLE = 'available'
    NOT_AVAILABLE = 'notAvailable'
    DISABLED = 'disabled'