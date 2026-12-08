from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from CRUD_Operations.database import get_db
from CRUD_Operations.models import Car, Customer, Booking, Payment, User, Rental
from CRUD_Operations.utils.auth_dependencies import get_current_admin
from sqlalchemy import func


# Defines dashboard API routes
router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# Retrieves overall car rental statistics
@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    total_cars = db.query(Car).count()

    available_cars = db.query(Car).filter(
        Car.status == "Available"
    ).count()

    rented_cars = db.query(Car).filter(
        Car.status == "Rented"
    ).count()

    total_customers = db.query(Customer).count()

    total_bookings = db.query(Booking).count()

    total_rentals = db.query(Rental).count()

    paid_payments = db.query(Payment).filter(
        Payment.payment_status == "Paid"
    ).all()

    total_revenue = sum(payment.amount for payment in paid_payments)
    total_payments = db.query(Payment).count()

    paid_payment_count = db.query(Payment).filter(
            Payment.payment_status == "Paid"
        ).count()

    pending_payment_count = db.query(Payment).filter(
            Payment.payment_status == "Pending"
        ).count()

    return {
        "total_cars": total_cars,
        "available_cars": available_cars,
        "rented_cars": rented_cars,
        "total_customers": total_customers,
        "total_bookings": total_bookings,
        "total_rentals": total_rentals,
        "total_revenue": total_revenue,
        "total_payments": total_payments,
        "paid_payments": paid_payment_count,
        "pending_payments": pending_payment_count,
    }

# Retrieves booking statistics by status
@router.get("/booking-report")
def get_booking_report(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    total_bookings = db.query(Booking).count()

    confirmed_bookings = db.query(Booking).filter(
        Booking.status == "Confirmed"
    ).count()

    cancelled_bookings = db.query(Booking).filter(
        Booking.status == "Cancelled"
    ).count()

    completed_bookings = db.query(Booking).filter(
        Booking.status == "Completed"
    ).count()

    return {
        "total_bookings": total_bookings,
        "confirmed_bookings": confirmed_bookings,
        "cancelled_bookings": cancelled_bookings,
        "completed_bookings": completed_bookings
    }

# Retrieves total revenue from paid payments
@router.get("/revenue-report")
def get_revenue_report(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    total_revenue = db.query(
        func.sum(Payment.amount)
    ).filter(
        Payment.payment_status == "Paid"
    ).scalar() or 0

    total_paid_payments = db.query(Payment).filter(
        Payment.payment_status == "Paid"
    ).count()

    total_pending_payments = db.query(Payment).filter(
        Payment.payment_status == "Pending"
    ).count()

    return {
        "total_revenue": total_revenue,
        "total_paid_payments": total_paid_payments,
        "total_pending_payments": total_pending_payments
    }

# Retrieves car availability statistics
@router.get("/car-availability-report")
def get_car_availability_report(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    available_cars = db.query(Car).filter(
        Car.status == "Available"
    ).count()

    rented_cars = db.query(Car).filter(
        Car.status == "Rented"
    ).count()

    maintenance_cars = db.query(Car).filter(
        Car.status == "Maintenance"
    ).count()

    return {
        "available_cars": available_cars,
        "rented_cars": rented_cars,
        "maintenance_cars": maintenance_cars
    }

# Retrieves the 5 most recent payments
@router.get("/recent-payments")
def get_recent_payments(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    recent_payments = db.query(Payment).order_by(
        Payment.id.desc()
    ).limit(5).all()

    return [
        {
            "id": payment.id,
            "booking_id": payment.booking_id,
            "amount": payment.amount,
            "payment_method": payment.payment_method,
            "payment_status": payment.payment_status,
            "payment_date": payment.payment_date
        }
        for payment in recent_payments
    ]