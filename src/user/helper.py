from passlib.context import CryptContext
from jose import jwt
from src.user.schema import UserResponse
from datetime import datetime,timedelta
from src.utils.settings import settings

pwd_context=CryptContext(
    schemes=['argon2']
)

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def create_access_token(user:dict):
    to_encode=user.copy()
    expire=datetime.utcnow()+timedelta(minutes=settings.TOKEN_EXPIRY_TIME)
    to_encode.update({'exp':expire})
    encode_jwt=jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm= "HS256"
    )
    return encode_jwt
