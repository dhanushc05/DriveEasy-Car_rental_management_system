import uuid
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from CRUD_Operations.database import get_db
from CRUD_Operations.models import Payment, Booking
from CRUD_Operations.schemas import PaymentCreate, PaymentUpdate, PaymentResponse
from CRUD_Operations.models import User
from CRUD_Operations.utils.auth_dependencies import get_current_admin


# Defines payment management API routes
router = APIRouter(prefix="/payments", tags=["Payment Management"])


# Creates a payment for an existing booking
@router.post("/", response_model=PaymentResponse)
def create_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    booking = db.query(Booking).filter(
        Booking.id == payment.booking_id
    ).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    existing_payment = db.query(Payment).filter(
        Payment.booking_id == payment.booking_id
    ).first()

    if existing_payment:
        raise HTTPException(status_code=400, detail="Payment already exists for this booking")

    amount = booking.total_amount

    if booking.status == "Completed":
        from CRUD_Operations.models import Rental

        rental = db.query(Rental).filter(
            Rental.booking_id == booking.id
        ).first()

        if rental:
            amount += rental.additional_charges

    new_payment = Payment(
        booking_id=booking.id,
        amount=amount,
        payment_method=payment.payment_method,
        payment_status="Pending"
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment


# Retrieves all payment records
@router.get("/", response_model=list[PaymentResponse])
def get_all_payments(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return db.query(Payment).all()

# Retrieves a payment using its ID
@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment_by_id(payment_id: int, db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    return payment


# Updates payment status
@router.put("/{payment_id}/status", response_model=PaymentResponse)
def update_payment_status(
    payment_id: int,
    payment_data: PaymentUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    payment = db.query(Payment).filter(
        Payment.id == payment_id
    ).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    allowed_statuses = ["Pending", "Paid", "Failed", "Refunded"]

    if payment_data.payment_status not in allowed_statuses:
        raise HTTPException(status_code=400, detail="Invalid payment status")

    payment.payment_status = payment_data.payment_status

    if payment_data.payment_status == "Paid":
        payment.payment_date = datetime.now()

        if not payment.transaction_id:
            payment.transaction_id = "DRV-" + uuid.uuid4().hex[:10].upper()

    db.commit()
    db.refresh(payment)

    return payment
