from fastapi import FastAPI , Response , status , Depends
from fastapi.params import Body 
import random
import psycopg  # PostgreSQL database adapter for Python
from psycopg.rows import dict_row # to return rows as dictionaries or it returns tuples by default only values of row
import time 
from app.database import engine  , get_db # Import the engine and models from the database module
from app import model as models  # Import the models from the model module
from sqlalchemy.orm import Session
from app import schemas
from typing import List, Optional
from app.routers import post , user , auth  # Import the routers for posts, users, and authentication




models.Base.metadata.create_all(bind=engine)  # Create all tables in the database defined by the models
app = FastAPI()




# backend database connections
while True:
    try :
        con = psycopg.connect(host="localhost", dbname = 'fastapi' , user = 'postgres' , password = 'root', row_factory=dict_row)
        cursor = con.cursor()
        print("Database connected successfully")
        break
    except Exception as e:
        print("Error connecting to the database:", e)
        print("Retrying in 2 seconds...")
        time.sleep(2)




my_post = [{'title': "first post", 'content': "this is my first post", 'id': 1}, 
           {'title': "second post", 'content': "this is my second post", 'id': 2}]


# def find_index_post(id):
#     for i,p in enumerate(my_post):
#         if p['id'] == id:
#             return i


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")  # path operation decorator  also can be called as route decorator
def root():   # async function is used to handle requests asynchronously
    return {"message": "welcome to my api!!!! "}     
