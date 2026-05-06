from pydantic import BaseModel , EmailStr
from datetime import datetime 


# schema for post 
class postbase(BaseModel):
    Title : str 
    content : str
    published : bool = True

class PostCreate(postbase):
     pass


class PostValue(postbase):
    id : int
    created_at :datetime 

    class config:  # Pydantic config
        orm_mode = True  # Enable ORM mode

class userBase(BaseModel):
    email : EmailStr
    password: str

class userValue(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime

    class config:
        orm_mode = True

class login(BaseModel):
    email : EmailStr
    password: str