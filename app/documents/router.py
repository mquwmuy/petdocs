from fastapi import APIRouter, Depends
from app.database import get_db
from app.core.security import get_current_user
from app.documents.schemas import DocumentCreate, DocumentResponse
from app.documents.service import create_document, get_documents


router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/", response_model=DocumentResponse)
def add_document(
    data: DocumentCreate,
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    return create_document(db, data, user.id)


@router.get("/", response_model=list[DocumentResponse])
def list_documents(
    db=Depends(get_db),
    user=Depends(get_current_user)
):
    return get_documents(db, user.id)