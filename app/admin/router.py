from fastapi import APIRouter, Depends
from app.database import get_db
from app.core.security import get_admin
from app.admin.schemas import AdminUserResponse
from app.admin.service import get_all_users


router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/users", response_model=list[AdminUserResponse])
def list_users(
    db=Depends(get_db),
    admin=Depends(get_admin)
):
    return get_all_users(db)