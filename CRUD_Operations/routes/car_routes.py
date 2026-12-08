
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from CRUD_Operations.database import get_db
from CRUD_Operations.models import Car
from CRUD_Operations.schemas import (
    CarCreate,
    CarUpdate,
    CarResponse
)
from CRUD_Operations.utils.auth_dependencies import (
    get_current_user,
    get_current_admin
)
from CRUD_Operations.models import User

router = APIRouter(
    prefix="/cars",
    tags=["Car Management"]
)


# 1. CREATE CAR
@router.post("/", response_model=CarResponse, status_code=201)
def create_car(
    car: CarCreate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
    ):
    new_car = Car(
        brand=car.brand,
        model=car.model,
        year=car.year,
        registration_number=car.registration_number,
        price_per_day=car.price_per_day
    )

    try:
        db.add(new_car)
        db.commit()
        db.refresh(new_car)

        return new_car

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Registration number already exists"
        )


# 2. GET ALL CARS
@router.get("/", response_model=list[CarResponse])
def get_all_cars(db: Session = Depends(get_db)):

    cars = db.query(Car).all()

    return cars


# 3. GET CAR BY ID
@router.get("/{car_id}", response_model=CarResponse)
def get_car_by_id(car_id: int, db: Session = Depends(get_db)):

    car = db.query(Car).filter(Car.id == car_id).first()

    if not car:
        raise HTTPException(
            status_code=404,
            detail="Car not found"
        )

    return car


# 4. UPDATE CAR
@router.put("/{car_id}", response_model=CarResponse)
def update_car(
    car_id: int,
    car_data: CarUpdate,
    db: Session = Depends(get_db),  
    current_admin: User = Depends(get_current_admin)
):

    car = db.query(Car).filter(Car.id == car_id).first()

    if not car:
        raise HTTPException(
            status_code=404,
            detail="Car not found"
        )

    update_data = car_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(car, key, value)

    try:
        db.commit()
        db.refresh(car)
        return car

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Registration number already exists"
        )


# 5. DELETE CAR

@router.delete("/{car_id}")
def delete_car(
    car_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    car = db.query(Car).filter(Car.id == car_id).first()

    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    try:
        db.delete(car)
        db.commit()

        return {"message": "Car deleted successfully"}

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cannot delete this car because it has existing bookings. Update its status instead."
        )