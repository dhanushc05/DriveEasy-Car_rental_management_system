from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import and_
from sqlalchemy.exc import IntegrityError

from CRUD_Operations.database import get_db
from CRUD_Operations.models import Car, Customer, Booking
from CRUD_Operations.schemas import (
    BookingCreate,
    BookingUpdate,
    BookingResponse
)
from CRUD_Operations.models import User
from CRUD_Operations.utils.auth_dependencies import get_current_admin

router = APIRouter(
    prefix="/bookings",
    tags=["Booking Management"]
)


# Checks whether the requested car is available for the dates
def check_availability(db, car_id, start_date, end_date, booking_id=None):

    query = db.query(Booking).filter(
        Booking.car_id == car_id,
        Booking.status != "Cancelled",
        Booking.start_date < end_date,
        Booking.end_date > start_date
    )

    # Excludes the current booking during an update
    if booking_id is not None:
        query = query.filter(Booking.id != booking_id)

    return query.first() is None


# CREATE BOOKING
@router.post("/", response_model=BookingResponse, status_code=201)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)):

    if booking.start_date >= booking.end_date:
        raise HTTPException(
            status_code=400,
            detail="End date must be after start date"
        )

    car = db.query(Car).filter(Car.id == booking.car_id).first()

    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    customer = db.query(Customer).filter(
        Customer.id == booking.customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    # Prevents overlapping bookings for the same car
    if not check_availability(
        db, booking.car_id, booking.start_date, booking.end_date
    ):
        raise HTTPException(
            status_code=409,
            detail="Car is already booked for these dates"
        )

    # Calculates rental days and total rental amount
    rental_days = (booking.end_date - booking.start_date).days
    total_amount = rental_days * car.price_per_day

    new_booking = Booking(
        car_id=booking.car_id,
        customer_id=booking.customer_id,
        start_date=booking.start_date,
        end_date=booking.end_date,
        total_amount=total_amount
    )

    try:
        db.add(new_booking)
        db.commit()
        db.refresh(new_booking)

        return new_booking

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Unable to create booking"
        )


# GET ALL BOOKINGS
@router.get("/", response_model=list[BookingResponse])
def get_all_bookings(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    return db.query(Booking).all()


# GET BOOKING BY ID
@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking


# UPDATE BOOKING
@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(
    booking_id: int,
    booking_data: BookingUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.status == "Cancelled":
        raise HTTPException(status_code=400, detail="Booking is cancelled")

    update_data = booking_data.model_dump(exclude_unset=True)

    car_id = update_data.get("car_id", booking.car_id)
    customer_id = update_data.get("customer_id", booking.customer_id)
    start_date = update_data.get("start_date", booking.start_date)
    end_date = update_data.get("end_date", booking.end_date)

    if start_date >= end_date:
        raise HTTPException(
            status_code=400,
            detail="End date must be after start date"
        )

    car = db.query(Car).filter(Car.id == car_id).first()

    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    # Checks availability while ignoring the current booking
    if not check_availability(
        db, car_id, start_date, end_date, booking_id
    ):
        raise HTTPException(
            status_code=409,
            detail="Car is already booked for these dates"
        )

    booking.car_id = car_id
    booking.customer_id = customer_id
    booking.start_date = start_date
    booking.end_date = end_date

    rental_days = (end_date - start_date).days
    booking.total_amount = rental_days * car.price_per_day

    try:
        db.commit()
        db.refresh(booking)
        return booking

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Unable to update booking")


# CANCEL BOOKING
@router.put("/{booking_id}/cancel")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.status == "Cancelled":
        raise HTTPException(status_code=400, detail="Booking already cancelled")

    # Cancels the booking without deleting its history
    booking.status = "Cancelled"

    db.commit()

    return {"message": "Booking cancelled successfully"}    


@router.delete("/{booking_id}")
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    db.delete(booking)
    db.commit()

    return {
        "message": "Booking deleted successfully"
    }