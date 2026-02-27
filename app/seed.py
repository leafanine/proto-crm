import uuid
from app.core.database import SessionLocal
from app.models.user import User
from app.utils.security import get_password_hash


def seed_data():
    db = SessionLocal()
    try:
        users_to_seed = [
            {
                "id": uuid.uuid4(),
                "username": "leafanine",
                "full_name": "Suchibhas Nanda",
                "password": "admin",
                "created_by": "system",
            },
            {
                "id": uuid.uuid4(),
                "username": "amansakuya",
                "full_name": "Aman Yadav",
                "password": "admin",
                "created_by": "system",
            },
        ]

        for user_data in users_to_seed:
            user = db.query(User).filter(User.username == user_data["username"]).first()
            if not user:
                new_user = User(
                    id=user_data["id"],
                    username=user_data["username"],
                    full_name=user_data["full_name"],
                    hashed_password=get_password_hash(user_data["password"]),
                    created_by=user_data["created_by"],
                )
                db.add(new_user)
                print(f"User {user_data['username']} seeded.")
            else:
                print(f"User {user_data['username']} already exists.")

        db.commit()
    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
