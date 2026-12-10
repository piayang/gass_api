from enum import Enum
from fastapi import  HTTPException ,Depends

from sqlalchemy.orm import Session
from app.core.deps import get_current_user
from app.models import User, UserRole, UserStatus

class User_permission(str, Enum):
    ROUND_OPEN = "round.open"
    ROUND_CLOSE = "round.close"
    RECORD_CREATE = "record.create"
    RECORD_APPROVE = "record.approve"
    RECORD_CANCEL = "record.cancel"
    MASTER_MANAGE = "master.manage"
    USER_MANAGE = "user.manage"
    
ROLE_PERMISSIONS: dict[UserRole, set[User_permission]] = {
    UserRole.ADMIN: set(User_permission),
    UserRole.MANAGER: {
        User_permission.ROUND_OPEN,
        User_permission.ROUND_CLOSE,
        User_permission.RECORD_CREATE,
        User_permission.RECORD_APPROVE,
        User_permission.RECORD_CANCEL,
        User_permission.MASTER_MANAGE,
    },
    UserRole.STAFF: {
        User_permission.ROUND_OPEN,
        User_permission.RECORD_CREATE,
    },
}

def require_perm(perm: User_permission):
    def checker(user: User = Depends(get_current_user)) -> User:
        if perm not in ROLE_PERMISSIONS.get(user.user_role, set()):
            raise HTTPException(
                status_code=403,
                detail=f"User {user.userid} ({user.user_role.value}) has no permission: {perm.value}",
            )
        return user

    return checker