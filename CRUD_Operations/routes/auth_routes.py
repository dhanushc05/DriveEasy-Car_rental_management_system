
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from CRUD_Operations.database import get_db
from CRUD_Operations.models import User
from CRUD_Operations.schemas import (
    UserCreate,
    UserLogin,
    UserResponse,
    TokenResponse
)
from CRUD_Operations.utils.security import (
    hash_password,
    verify_password,
    create_access_token
)


# Defines authentication API routes
router = APIRouter(prefix="/auth", tags=["Authentication"])


# Registers a new customer
@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(status_code=409, detail="Email already registered")

    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password),
        role="Customer"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Authenticates user and generates JWT token
@router.post("/login", response_model=TokenResponse)
def login_user(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not verify_password(user.password, existing_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not existing_user.is_active:
        raise HTTPException(status_code=403, detail="User account is inactive")

    access_token = create_access_token(
        data={"sub": existing_user.email, "role": existing_user.role}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
