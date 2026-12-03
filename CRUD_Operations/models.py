
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from CRUD_Operations.database import Base
from sqlalchemy import ForeignKey, Date
from sqlalchemy.sql import func

class Car(Base):

    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    brand = Column(String(100), nullable=False)

    model = Column(String(100), nullable=False)

    year = Column(Integer, nullable=False)

    registration_number = Column(
        String(50),
        unique=True,
        nullable=False
    )

    price_per_day = Column(Float, nullable=False)

    status = Column(
        String(50),
        default="Available",
        nullable=False
    )


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(15), unique=True, nullable=False)
    address = Column(String(255), nullable=False)
    license_number = Column(String(50), unique=True, nullable=False)


# Booking Management Model
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    car_id = Column(Integer, ForeignKey("cars.id"), nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String(30), default="Confirmed", nullable=False)



class Rental(Base):
    __tablename__ = "rentals"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False, unique=True)

    pickup_date = Column(DateTime, nullable=True)
    expected_return_date = Column(DateTime, nullable=False)
    actual_return_date = Column(DateTime, nullable=True)

    status = Column(String(30), default="Active", nullable=False)
    additional_charges = Column(Float, default=0.0, nullable=False)



# Defines the payment database table
class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False)

    amount = Column(Float, nullable=False)
    payment_method = Column(String(50), nullable=False)
    payment_status = Column(String(30), default="Pending", nullable=False)

    transaction_id = Column(String(100), unique=True, nullable=True)
    payment_date = Column(DateTime, nullable=True)



# Defines the user database table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(30), default="Customer", nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
