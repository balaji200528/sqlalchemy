from sqlalchemy import Column,Integer,String
from db import Base


class Student(Base):
    __tablename__="student"
    id=Column(Integer,primary_key=True)
    name=Column(String(100))
    email=Column(String(100))
    age=Column(Integer)    
    city=Column(String(100))
