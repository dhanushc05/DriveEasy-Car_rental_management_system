# 🚗 DriveEasy – Car Rental Management System

## 📌 Project Overview

DriveEasy is a Car Rental Management System developed using **Python, FastAPI, SQLAlchemy, MySQL, HTML, CSS, and JavaScript**.

The application helps manage car rentals through a web-based interface and REST APIs. It provides functionality for managing cars, customers, bookings, rentals, payments, user authentication, and dashboard reports.

## 🛠️ Technologies Used

### Backend
- Python
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic
- JWT Authentication

### Frontend
- HTML5
- CSS3
- JavaScript

### Tools
- Visual Studio Code
- MySQL Workbench
- Postman
- Swagger UI
- Git and GitHub

## 📂 Main Modules

1. **Car Management** – Add, view, update, and delete cars.
2. **Customer Management** – Manage customer information.
3. **Booking Management** – Manage bookings and validate booking dates.
4. **Rental Management** – Start rentals, process returns, and calculate late charges.
5. **Payment Management** – Manage payment records and payment statuses.
6. **Authentication and Authorization** – Secure login using JWT and Admin role-based access.
7. **Dashboard and Reports** – View system statistics, booking reports, revenue reports, and car availability.

## ✨ Key Features

- Complete CRUD operations.
- JWT-based user authentication.
- Role-based access control for Admin users.
- Booking date validation and availability checking.
- Rental return management.
- Automatic late-charge calculation.
- Payment status management.
- Dashboard statistics and recent payment details.
- Booking reports.
- Revenue reports.
- Car availability reports.
- Frontend integration with FastAPI APIs.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/dhanushc05/DriveEasy-Car_rental_management_system.git
```

### 2. Navigate to the Project Folder

```bash
cd DriveEasy-Car_rental_management_system
```

### 3. Create a Virtual Environment

```bash
python -m venv drive_easy
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\drive_easy\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory and configure your MySQL database connection and authentication settings.

**Note:** Do not upload your `.env` file or secret credentials to GitHub.

### 7. Run the Application

```bash
python -m uvicorn main:app --reload
```

## 🌐 API Documentation

Once the FastAPI server is running, access Swagger UI:

http://127.0.0.1:8000/docs

Alternative API documentation:

http://127.0.0.1:8000/redoc

## 🗄️ Database

- Database: MySQL
- Database Name: `CRMS`
- ORM: SQLAlchemy

## 📁 Frontend

The frontend is developed using HTML, CSS, and JavaScript.

It provides interfaces for:
- Login
- Dashboard
- Cars
- Customers
- Bookings
- Rentals
- Payments
- Reports

## 🧪 Testing

The backend API functionality has been tested using Postman and automated tests using Pytest.

## 🚀 Project Status

Backend development, frontend integration, and initial API testing completed.

## 👨‍💻 Developer

**Dhanush Chandrasekar**

GitHub: https://github.com/dhanushc05

---

⭐ If you find this project useful, feel free to explore the repository!

![Login](CRUD_Operations/frontend/screenshots/login.png.png)
![Dashboard](CRUD_Operations/frontend/screenshots/dashboard.png.png)
![Cars](CRUD_Operations/frontend/screenshots/carlist.png.png)
![Customers](CRUD_Operations/frontend/screenshots/customers.png.png)
![Bookings](CRUD_Operations/frontend/screenshots/bookings.png.png)
![Rentals](CRUD_Operations/frontend/screenshots/rentals.png.png)
![Payments](CRUD_Operations/frontend/screenshots/payments.png.png)
![Reports](CRUD_Operations/frontend/screenshots/reports.png.png)