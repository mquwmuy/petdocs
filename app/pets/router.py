from fastapi import APIRouter, Depends
from app.database import get_db
from app.core.security import get_current_user
from app.pets.schemas import PetCreate, PetResponse
from app.pets.service import create_pet, get_pets


router = APIRouter(prefix="/pets", tags=["Pets"])


@router.post("/", response_model=PetResponse)
def add_pet(
    data: PetCreate,
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    return create_pet(db, data, user.id)


@router.get("/", response_model=list[PetResponse])
def list_pets(
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    return get_pets(db, user.id)