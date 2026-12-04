from app.models import Pet


def create_pet(db, data, user_id):
    pet = Pet(
        name=data.name,
        species=data.species,
        breed=data.breed,
        owner_id=user_id
    )

    db.add(pet)
    db.commit()
    db.refresh(pet)

    return pet


def get_pets(db, user_id):
    return db.query(Pet).filter(
        Pet.owner_id == user_id
    ).all()