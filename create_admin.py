from CRUD_Operations.database import SessionLocal
from CRUD_Operations.models import User
from CRUD_Operations.utils.security import hash_password

db = SessionLocal()

try:
    email = "admin@driveeasy.com"

    existing_admin = db.query(User).filter(
        User.email == email
    ).first()

    if existing_admin:
        print("Admin account already exists")
    else:
        admin = User(
            name="DriveEasy Admin",
            email=email,
            hashed_password=hash_password("Admin@123"),
            role="Admin",
            is_active=True
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully")

finally:
    db.close()