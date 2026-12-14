from fastapi import APIRouter,Depends
from src.utils.db import Base,get_db
from src.user import controller,schema


user_routes=APIRouter(prefix='/auth')

@user_routes.post('/register')
def user_register(body:schema.UserRegisterSchema,db=Depends(get_db)):
    return controller.user_register(body,db)

@user_routes.post('/login')
def user_login(body:schema.UserLoginSchema,db=Depends(get_db)):
    return controller.user_login(body,db)