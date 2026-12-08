
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from CRUD_Operations.database import engine, Base
from CRUD_Operations import models
from CRUD_Operations.routes import car_routes,customer_routes,booking_routes,rental_routes, payment_routes, auth_routes, dashboard_routes


# Create database tables automatically
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="DriveEasy",
    description="Car Rental Management API using FastAPI, SQLAlchemy and MySQL",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Register car management routes
app.include_router(car_routes.router)
app.include_router(customer_routes.router)
app.include_router(booking_routes.router)
app.include_router(rental_routes.router)
app.include_router(payment_routes.router)
app.include_router(auth_routes.router)
app.include_router(dashboard_routes.router)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to DriveEasy Car Rental Management System"
    }
