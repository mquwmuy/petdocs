from pydantic import BaseModel


class DocumentCreate(BaseModel):
    title: str
    document_type: str
    description: str = ""
    pet_id: int


class DocumentResponse(DocumentCreate):
    id: int

    model_config = {"from_attributes": True}