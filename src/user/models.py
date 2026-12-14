from src.utils.db import Base
from sqlalchemy import Column,Integer,String,Boolean,Enum
from src.utils.constant import User_Roles_Enum
class UserModel(Base):
    __tablename__='User'

    id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    firstname=Column(String(255),nullable=False)
    lastname=Column(String(255),nullable=False)
    email=Column(String(255),nullable=False,unique=True)
    password=Column(String(255),nullable=False)
    is_active=Column(Boolean,default=True)
    role=Column(Enum(User_Roles_Enum),default=User_Roles_Enum.USER)