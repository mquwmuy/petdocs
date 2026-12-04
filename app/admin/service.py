from app.models import User


def get_all_users(db):
    return db.query(User).all()