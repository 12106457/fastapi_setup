from src.utils.db import Base
from sqlalchemy import Column,Integer,String,Text,Enum,ForeignKey
from src.utils.constant import Task_Priority_Enum,Task_Status_Enum
from sqlalchemy.orm import relationship
class TaskModel(Base):
    __tablename__='tasks'

    id=Column(Integer,primary_key=True,autoincrement=True,index=True)
    title=Column(String(255),nullable=False)
    description=Column(Text,nullable=True)
    priority=Column(Enum(Task_Priority_Enum),default=Task_Priority_Enum.LOW)
    status=Column(Enum(Task_Status_Enum),default=Task_Status_Enum.PENDING)
    # Foreign key
    user_id=Column(Integer,ForeignKey("user.id",ondelete="CASCADE"))

    # Relationship with users
    user=relationship('UserModel',back_populates="tasks")