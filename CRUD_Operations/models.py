
from sqlalchemy import Column, Integer, String, Float
from CRUD_Operations.database import Base
from sqlalchemy import ForeignKey, Date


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