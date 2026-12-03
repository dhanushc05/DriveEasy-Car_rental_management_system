# DriveEasy – Car Rental Management System

## Project Overview
DriveEasy is a Car Rental Management System developed using Python, FastAPI, SQLAlchemy, and MySQL.

It provides APIs to manage cars, customers, bookings, rentals, payments, authentication, and dashboard reports.

## Technologies Used
- Python
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic
- JWT Authentication
- Postman

## Main Modules
1. Car Management
2. Customer Management
3. Booking Management
4. Rental Management
5. Payment Management
6. Authentication and Authorization
7. Dashboard and Reports

## Features
- CRUD operations
- JWT-based authentication
- Admin role-based access control
- Booking date validation
- Rental return and late-charge calculation
- Payment status management
- Dashboard statistics
- Booking and revenue reports
- Car availability reports

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Configure the `.env` file with your MySQL database credentials.
5. Run the application:

   `python -m uvicorn main:app --reload`

## API Documentation

After starting the server, open:

`http://127.0.0.1:8000/docs`

## Database
MySQL database: `CRMS`

## Project Status
Backend development and initial API testing completed.