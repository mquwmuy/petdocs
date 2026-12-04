from fastapi import HTTPException
from app.models import Document, Pet
from app.tasks import notify_document


def create_document(db, data, user_id):
    pet = db.query(Pet).filter(
        Pet.id == data.pet_id,
        Pet.owner_id == user_id
    ).first()

    if not pet:
        raise HTTPException(404, "Pet not found")

    document = Document(
        title=data.title,
        document_type=data.document_type,
        description=data.description,
        pet_id=data.pet_id
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    notify_document.delay(document.title)

    return document


def get_documents(db, user_id):
    return db.query(Document).join(Pet).filter(
        Pet.owner_id == user_id
    ).all()