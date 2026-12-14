from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from fastapi import Depends,HTTPException,status
from jose import jwt,JWTError
from src.utils.settings import settings
security=HTTPBearer()
def verify_token(credentials:HTTPAuthorizationCredentials=Depends(security)):
    token=credentials.credentials

    exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"message":"Invalid token"})

    try:
        payload=jwt.decode(token,settings.SECRET_KEY,algorithms=["HS256"])
        email=payload.get('sub')
        role=payload.get('role')

        if email is None or role is None:
            raise exception
    except JWTError:
        raise exception

    return {
                "email":email,
                "role":role
            }

def required_roles(allowed_roles:list[str]):
    def role_checker(user=Depends(verify_token)):
        if user["role"] not in allowed_roles:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"message":"required permission"})

        return user
    return role_checker
    