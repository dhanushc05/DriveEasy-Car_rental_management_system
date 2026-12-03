
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError

DB_USER = "root"
DB_PASSWORD = "2005"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "CRMS"

# Connect to MySQL server
server_url = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/"
)

try:
    server_engine = create_engine(server_url)

    # Create database if it doesn't exist
    with server_engine.connect() as connection:
        connection.execute(
            text(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
        )

    server_engine.dispose()

    # Connect to CRMS database
    database_url = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )

    # Check database connection
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    print(f"Database '{DB_NAME}' created and connected successfully.")

except SQLAlchemyError as error:
    print("Database connection failed:")
    print(error)
    raise

# Create SQLAlchemy session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Create Base class
Base = declarative_base()

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
