
from pydantic import BaseModel, ConfigDict, Field, EmailStr
from typing import Optional
from datetime import date,datetime


#1. Create Car
class CarCreate(BaseModel):

    brand: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1886, le=2100)
    registration_number: str = Field(min_length=1, max_length=50)
    price_per_day: float = Field(gt=0)


# Update Car
class CarUpdate(BaseModel):

    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    registration_number: Optional[str] = None
    price_per_day: Optional[float] = None
    status: Optional[str] = None


# Car Response
class CarResponse(BaseModel):

    id: int
    brand: str
    model: str
    year: int
    registration_number: str
    price_per_day: float
    status: str
    image_url: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)


# 2.Customer registration validation
class CustomerCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str
    phone: str
    address: str
    license_number: str


# Allows partial customer updates
class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    license_number: Optional[str] = None


# Customer API response structure
class CustomerResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    address: str
    license_number: str

    # Allows reading data from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)



# 3.Validates new booking details
class BookingCreate(BaseModel):
    car_id: int
    customer_id: int
    start_date: date
    end_date: date


# Allows updating booking details
class BookingUpdate(BaseModel):
    car_id: Optional[int] = None
    customer_id: Optional[int] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


# Defines booking response structure
class BookingResponse(BaseModel):
    id: int
    car_id: int
    customer_id: int
    start_date: date
    end_date: date
    total_amount: float
    status: str

    model_config = ConfigDict(from_attributes=True)


# Defines rental creation request structure
class RentalCreate(BaseModel):
    booking_id: int


# Defines rental return request structure
class RentalReturn(BaseModel):
    actual_return_date: datetime


# Defines rental response structure
class RentalResponse(BaseModel):
    id: int
    booking_id: int
    pickup_date: Optional[datetime] = None
    expected_return_date: datetime
    actual_return_date: Optional[datetime] = None
    status: str
    additional_charges: float

    # Allows SQLAlchemy model objects to be converted into response data
    model_config = ConfigDict(from_attributes=True)


# Defines payment creation request structure
class PaymentCreate(BaseModel):
    booking_id: int
    payment_method: str


# Defines payment status update request structure
class PaymentUpdate(BaseModel):
    payment_status: str


# Defines payment response structure
class PaymentResponse(BaseModel):
    id: int
    booking_id: int
    amount: float
    payment_method: str
    payment_status: str
    transaction_id: Optional[str] = None
    payment_date: Optional[datetime] = None

    # Allows SQLAlchemy model objects to be converted into response data
    model_config = ConfigDict(from_attributes=True)



# Defines user registration request structure
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


# Defines user login request structure
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Defines user response structure
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool

    # Converts SQLAlchemy model objects into response data
    model_config = ConfigDict(from_attributes=True)


# Defines JWT token response structure
class TokenResponse(BaseModel):
    access_token: str
    token_type: str
