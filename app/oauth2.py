from jose import JWTError , jwt 
from datetime import datetime , timedelta 


#secret key  , to get secret code run "openssl rand -hex 32" in command line
#algo
#token expiration

SECRET_KEY = "b20152083b2f829cef37a752b1c95a848e61bbd3ebcf7171a7419a7fc7619e4f"
ALGORITHM = "HS256"
expiration = 30

def create_access_token(data: dict):
    to_encode= data.copy()  # Create a copy of the data dictionary to avoid modifying the original
    expire = datetime.now() + timedelta(minutes=expiration)  # Set the expiration time for the token
    to_encode.update({'exp': expire})
    jwt_token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return jwt_token