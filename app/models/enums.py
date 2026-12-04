import enum

from sqlalchemy import Enum


class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    RESIGNED = "resigned"


class RecordStatus(str, enum.Enum):
    ACTIVE = "active"
    CANCELED = "canceled"


class RoundStatus(str, enum.Enum):
    OPEN = "open"
    CLOSE = "close"


class UseStatus(str, enum.Enum):
    USE = "use"
    UNUSE = "unuse"

class ApproveStatus(str, enum.Enum):
    OPEN = "open"
    APPROVED = "approved"
    CANCELED = "canceled"

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    STAFF = "staff"
    
def enum_column(enum_cls):
    return Enum(enum_cls, values_callable=lambda e: [m.value for m in e], length=20)