from sqlalchemy import create_engine 
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker 

SQLALCHEMY_DATABASE_URL = "postgresql+psycopg://postgres:root@localhost/fastapi"  # Adjust the URL as per your database configuration

engine = create_engine(SQLALCHEMY_DATABASE_URL)  # Create the SQLAlchemy engine

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Create a session local factory .session is used to interact with the database

Base = declarative_base()  # Create a base class for declarative models , which will be used to define the database models
                           # declarative_base() is a factory function that constructs a base class for declarative class definitions. 

# boiler ccode for database session management
# This code creates a new database session for each request and closes it after the request is completed
def get_db():
    db = SessionLocal()  # Create a new database session
    try:
        yield db  # Yield the session to be used in the request
    finally:
        db.close()  # Close the session after the request is completed