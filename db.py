from sqlalchemy import create_engine, engine
from sqlalchemy.orm import sessionmaker,declarative_base
DATABASE_URL="mysql+pymsql://root:root@localhost:3306//student_db"
engine=create_engine(DATABASE_URL,echo=True)
session=sessionmaker(bind=engine)
Base=declarative_base()