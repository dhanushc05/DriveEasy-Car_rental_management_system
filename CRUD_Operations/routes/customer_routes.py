from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from CRUD_Operations.database import get_db
from CRUD_Operations.models import Customer
from CRUD_Operations.schemas import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)
from CRUD_Operations.models import Customer, User
from CRUD_Operations.utils.auth_dependencies import get_current_admin

# Customer Management API router
router = APIRouter(
    prefix="/customers",
    tags=["Customer Management"]
)


# CREATE CUSTOMER
@router.post("/", response_model=CustomerResponse, status_code=201)
def create_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    new_customer = Customer(**customer.model_dump())

    try:
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)

        return new_customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email, phone or license number already exists"
        )


# GET ALL CUSTOMERS
@router.get("/", response_model=list[CustomerResponse])
def get_all_customers(db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    return db.query(Customer).all()


# GET CUSTOMER BY ID
@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


# UPDATE CUSTOMER
@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(
    customer_id: int,
    customer_data: CustomerUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # Updates only the fields provided in the request
    update_data = customer_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(customer, key, value)

    try:
        db.commit()
        db.refresh(customer)

        return customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email, phone or license number already exists"
        )


# DELETE CUSTOMER

@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    current_admin: User = Depends(get_current_admin)

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    try:
        db.delete(customer)
        db.commit()

        return {"message": "Customer deleted successfully"}

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Cannot delete customer because booking records exist."
        )