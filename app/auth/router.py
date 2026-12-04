from fastapi import APIRouter, Depends, Request
from fastapi.security import OAuth2PasswordRequestForm
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.database import get_db
from app.auth.schemas import UserRegister, UserResponse, Token
from app.auth.service import register_user, login_user
from app.core.security import get_current_user


router = APIRouter(prefix="/auth", tags=["Auth"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/register", response_model=UserResponse)
def register(data: UserRegister, db=Depends(get_db)):
    return register_user(db, data)


@router.post("/login", response_model=Token)
@limiter.limit("5/minute")
def login(
    request: Request,
    form: OAuth2PasswordRequestForm = Depends(),
    db=Depends(get_db)
):
    return login_user(db, form.username, form.password)


@router.get("/me", response_model=UserResponse)
def get_profile(user=Depends(get_current_user)):
    return user