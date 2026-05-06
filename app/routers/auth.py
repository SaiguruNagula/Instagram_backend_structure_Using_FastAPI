from fastapi import APIRouter, Depends, status, Response , HTTPException
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app import schemas, utils , model , oauth2
from app.database import get_db


router = APIRouter(tags = ["auth"])

#checking for user credentials 
@router.post("/login")
def login(user_credentials :OAuth2PasswordRequestForm = Depends() , db:Session = Depends(get_db)):              # we are using Oauth2 password re .. instead of  tradation schema 
    user = db.query(model.user).filter(model.user.email == user_credentials.username).first()       # and it has 2 feilds {"username":'qwqeqwr' , "password": "nwrrhf" }
    if user is None:                                                                                # in our case it is email in username feild , email is stored under username
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid credentials") 
  
    if not utils.verify(user_credentials.password, user.password):                                     # it will not take standard json input from postman , insted it will take form-data
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
    #create a token 
    #return token 
    access_token = oauth2.create_access_token(data={"user_id": user.id})

    return {"Token": access_token , "token_type": "bearer"}