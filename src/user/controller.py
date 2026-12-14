from src.user import schema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException,status
from src.user.helper import hash_password,verify_password,create_access_token

def user_register(body:schema.UserRegisterSchema,db:Session):
    e_user=db.query(UserModel).filter(UserModel.email==body.email).first()
    if e_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail={"message":"email is already..."})

    hashed_password=hash_password(body.password)
    new_user=UserModel(
        firstname=body.firstname,
        lastname=body.lastname,
        email=body.email,
        password=hashed_password,
        role=body.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message":"user registation successfully...",
        "data": schema.UserResponse.model_validate(new_user)
    }

def user_login(body:schema.UserLoginSchema,db:Session):
    e_user=db.query(UserModel).filter(UserModel.email==body.email).first()
    if not e_user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail={"message":"Invalid user creditionals"})

    if not verify_password(body.password,e_user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail={"message":"Invalid user creditionals"})

    token_data={"sub":e_user.email,"role":e_user.role}
    token=create_access_token(token_data)

    return {
        "message":"login successfull...",
        "access_token":token,
        "access_type":"Bearer",
        "user_data":schema.UserResponse.model_validate(e_user)
    }
    