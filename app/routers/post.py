from fastapi import FastAPI , Response , status , Depends , APIRouter
from sqlalchemy.orm import Session
from app import model as models 
from app import schemas 
from app.database import get_db
from typing import List, Optional 

router = APIRouter(
    prefix = "/post",
    tags = ["post"]
)

# to get all posts
@router.get("/" , response_model = List[schemas.PostValue]) # response model is used to define and then list is used to retrive all post 
def get_postS(db:Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM posts""")
    # posts = cursor.fetchall()

    # using SQLAlchemy ORM to get all posts
    posts = db.query(models.Post).all() 
    return posts

# to create a new post
@router.post("/", status_code=status.HTTP_201_CREATED, response_model = schemas.PostValue)
def create_post(posts : schemas.PostCreate , db:Session = Depends(get_db)):
    # cursor.execute("""INSERT INTO posts ("Title", content , published) VALUES (%s, %s , %s) RETURNING * """, (posts.Title, posts.content, posts.published))
    # new_post = cursor.fetchone()  # fetch the newly created post
    # con.commit()

     # Create a new post instance using the SQLAlchemy model
    new_post = models.Post(**posts.model_dump())  # Create a new Post instance
    db.add(new_post)
    db.commit()
    db.refresh(new_post)  # Refresh the instance to get the updated data from the database

    
    return  new_post


# to get a single post by id 
@router.get("/{id}", response_model = schemas.PostValue)
def get_post(id: int , response : Response, db: Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM posts WHERE id = %s""", (str(id),))
    # post = cursor.fetchone()

    # using SQLAlchemy ORM to get a single post by id
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post is None:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"error": "Post not found"}
    return {"data" :post}

# to delete a post by id
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, response: Response , db: Session = Depends(get_db)):
    # cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""", (str(id),))
    # deleted_post = cursor.fetchone()
    # con.commit()
    post = db.query(models.Post).filter(models.Post.id == id)
    if post.first() is None:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"error": "Post not found"}

    post.delete(synchronize_session=False)  # Delete the post from the database
    db.commit()  # Commit the changes to the database
    return Response(status_code=status.HTTP_204_NO_CONTENT)  


# update post
@router.put("/{id}", status_code = status.HTTP_202_ACCEPTED, response_model = schemas.PostValue)
def update_post(id: int , update_post : schemas.PostCreate , response : Response , db: Session = Depends(get_db)):
    # cursor.execute("""UPDATE posts SET "Title" = %s , content = %s , published = %s WHERE id = %s RETURNING *""",
    #                (update_post.Title, update_post.content, update_post.published, str(id)))
    # my_post = cursor.fetchall()
    # con.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post is None:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"error": "Post not found"}
    post_query.update(update_post.model_dump(), synchronize_session = False)
    db.commit()

    
    return {"data": post_query.first()}  # return the updated post  