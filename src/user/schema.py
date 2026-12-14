from pydantic import BaseModel,ConfigDict
from typing import Optional
from src.utils.constant import User_Roles_Enum
class UserRegisterSchema(BaseModel):
    firstname:str
    lastname:str
    email:str
    password:str
    role:Optional[User_Roles_Enum]|None

class UserResponse(BaseModel):
    id:int
    firstname:str
    lastname:str
    email:str
    role:str
    is_active:bool

    model_config=ConfigDict(from_attributes=True)


class UserLoginSchema(BaseModel):
    email:str
    password:str
