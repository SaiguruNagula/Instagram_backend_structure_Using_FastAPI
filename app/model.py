from app.database import Base
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP 
from sqlalchemy import Column , Integer, String , Boolean 


class Post(Base):
    __tablename__ = "posts" 
    id = Column(Integer, primary_key=True, nullable=False)  # Primary key for the post
    Title = Column(String, nullable=False)  # Title of the post
    content = Column(String, nullable=False)  # Content of the post
    published = Column(Boolean,server_default='True' , nullable=False)  # Published status of the post
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('NOW()'))  # Creation timestamp of the post

class user(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, nullable=False, unique=True)  # Email of the user
    password = Column(String, nullable=False)  # Password of the user
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('NOW()')) 
    
    