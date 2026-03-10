
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class User(Base):

    __tablename__ = "users"

    #id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), primary_key=True, unique=True, index=True)
    password = Column(String(255))
