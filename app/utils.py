from passlib.context import CryptContext # For password hashing

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")  # Create a password context for hashing passwords

def hash(password : str):
    return pwd.hash(password)  # Hash the password using the password context

def verify(plain_password: str, hashed_password: str) -> bool:
    return pwd.verify(plain_password, hashed_password)