from pydantic import BaseModel


class PetCreate(BaseModel):
    name: str
    species: str
    breed: str = ""


class PetResponse(PetCreate):
    id: int
    owner_id: int

    model_config = {"from_attributes": True}