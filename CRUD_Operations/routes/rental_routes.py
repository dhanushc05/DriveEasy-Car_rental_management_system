
from datetime import datetime, time
from math import ceil

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from CRUD_Operations.database import get_db
from CRUD_Operations.models import Rental, Booking, Car
from CRUD_Operations.schemas import RentalCreate, RentalReturn, RentalResponse
from CRUD_Operations.models import User
from CRUD_Operations.utils.auth_dependencies import get_current_admin


# Defines rental management API routes
router = APIRouter(prefix="/rentals", tags=["Rental Management"])


# Starts a rental using an existing booking
@router.post("/start", response_model=RentalResponse)
def start_rental(rental: RentalCreate, db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    booking = db.query(Booking).filter(
        Booking.id == rental.booking_id
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.status == "Cancelled":
        raise HTTPException(status_code=400, detail="Cannot start a cancelled booking")

    existing_rental = db.query(Rental).filter(
        Rental.booking_id == rental.booking_id
    ).first()

    if existing_rental:
        raise HTTPException(status_code=400, detail="Rental already exists")

    car = db.query(Car).filter(Car.id == booking.car_id).first()

    if not car or car.status != "Available":
        raise HTTPException(status_code=400, detail="Car is not available")

    new_rental = Rental(
        booking_id=booking.id,
        pickup_date=datetime.now(),
        expected_return_date=datetime.combine(
            booking.end_date, time(23, 59, 59)
        ),
        status="Active",
        additional_charges=0.0
    )

    car.status = "Rented"

    db.add(new_rental)
    db.commit()
    db.refresh(new_rental)

    return new_rental


# Retrieves all rental records
@router.get("/", response_model=list[RentalResponse])
def get_all_rentals(db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    return db.query(Rental).all()


# Retrieves a rental using its ID
@router.get("/{rental_id}", response_model=RentalResponse)
def get_rental_by_id(rental_id: int, db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    rental = db.query(Rental).filter(
        Rental.id == rental_id
    ).first()

    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")

    return rental


# Records car return and calculates late charges
@router.put("/{rental_id}/return", response_model=RentalResponse)
def return_rental(
    rental_id: int,
    rental_data: RentalReturn,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    rental = db.query(Rental).filter(
        Rental.id == rental_id
    ).first()

    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")

    if rental.status != "Active":
        raise HTTPException(status_code=400, detail="Rental is already completed")

    if rental_data.actual_return_date < rental.pickup_date:
        raise HTTPException(status_code=400, detail="Invalid return date")

    booking = db.query(Booking).filter(
        Booking.id == rental.booking_id
    ).first()

    car = db.query(Car).filter(Car.id == booking.car_id).first()

    late_days = 0

    if rental_data.actual_return_date > rental.expected_return_date:
        late_seconds = (
            rental_data.actual_return_date - rental.expected_return_date
        ).total_seconds()

        late_days = ceil(late_seconds / 86400)

    # Uses the daily rental price as the late fee per day
    rental.additional_charges = late_days * car.price_per_day

    rental.actual_return_date = rental_data.actual_return_date
    rental.status = "Completed"

    car.status = "Available"
    booking.status = "Completed"

    db.commit()
    db.refresh(rental)

    return rental
