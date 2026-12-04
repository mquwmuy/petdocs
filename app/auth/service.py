from fastapi import HTTPException
from app.models import User
from app.core.security import hash_password, verify_password
from app.core.security import create_access_token


def register_user(db, data):
    existing = db.query(User).filter(User.email == data.email).first()

    if existing:
        raise HTTPException(400, "Email already registered")

    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        role="user"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login_user(db, email, password):
    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(401, "Invalid email or password")

    token = create_access_token({"sub": str(user.id)})

    return {"access_token": token, "token_type": "bearer"}