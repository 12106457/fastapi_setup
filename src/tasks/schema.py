from pydantic import BaseModel
from typing import Optional
from src.utils.constant import Task_Priority_Enum,Task_Status_Enum
class taskSchema(BaseModel):
    title:str
    description:str
    priority: Optional[Task_Priority_Enum] | None
    status: Optional[Task_Status_Enum] | None

class taskUpdateSchema(BaseModel):
    id:int
    title:str
    description:str
    priority: Optional[Task_Priority_Enum] | None
    status: Optional[Task_Status_Enum] | None
class taskResponseSchema(BaseModel):
    id:int
    title:str
    description:str
    priority: Optional[Task_Priority_Enum] | None
    status: Optional[Task_Status_Enum] | None