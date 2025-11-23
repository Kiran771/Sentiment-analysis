from sentiment_analysis.core.psql_config import Base
from sqlalchemy import Column, Integer, String,DateTime

class UserInput(Base):
    __tablename__ = "user_inputs"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    input_text = Column(String(100), nullable=False)

class UserRegistration(Base):
    __tablename__="user_registrations"
    user_id=Column(Integer, primary_key=True,index=True,autoincrement=True)
    name=Column(String(100),nullable=False)
    dob=Column(DateTime,nullable=False)
    contact_number=Column(String(10),nullable=False,unique=True)
    email=Column(String(100),nullable=False,unique=True)