from fastapi import FastAPI , Response , status , Depends , APIRouter
from sqlalchemy.orm import Session
from app import model as models 
from app import schemas , utils
from app.database import get_db

router = APIRouter(
    prefix = "/user",
    tags = ["user"]
)

@router .post("/" , status_code = status.HTTP_201_CREATED , response_model = schemas.userValue)
def created_user(user : schemas.userBase , db:Session =Depends(get_db) ):

    hash_password = utils.hash(user.password)
    user.password = hash_password
    new_user = models.user(**user.model_dump())  # Create a new Post instance
    db.add(new_user)
    db.commit()
    db.refresh(new_user)  # Refresh the instance to get the updated data from the database

    return new_user


@router.get("/{id}",response_model = schemas.userValue)
def get_user(id: int, response: Response, db: Session = Depends(get_db)):
    user = db.query(models.user).filter(models.user.id == id).first()
    if user is None:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"error": "User not found"}
    return user