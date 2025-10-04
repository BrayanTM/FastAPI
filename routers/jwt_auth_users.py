### FastAPI JWT Authentication ###


import jwt
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone


# JWT Configuration
ALGORITHM = "HS256"
ACCESS_TOKEN_DURATION = 1  # minutes

# JWT Secret Key
SECRET = "c969e2ee8f6ab78fd99eac5e02f11f46c9882d4c4f36ce775599063a6af91f33" # openssl rand -hex 32


router = APIRouter()


oauth2 = OAuth2PasswordBearer(tokenUrl="login")


crypt = CryptContext(schemes=["bcrypt"])


# Define user models
class User(BaseModel):
    username: str
    full_name: str
    email: str
    disabled: bool


# Extend User model to include password
class UserDB(User):
    password: str


# Simulated user database
users_db = {
    "jose": {
        "username": "jose",
        "full_name": "Jose Brayan",
        "email": "jose@example.com",
        "disabled": False,
        "password": "$2a$12$lqeYmyrwnzN5VesfUqo6kOiHH9UYW83EInzGGKe2EeJlFDeboEnBS"
    },
    "diego": {
        "username": "diego",
        "full_name": "Diego Maradona",
        "email": "diego@example.com",
        "disabled": True,
        "password": "$2a$12$aHuL/r2UfH/kqcoX0BNXv.CKbM3eeZ7aqCa3pOkyFxyUklJSAcIIC"
    }
}


# Search user in the simulated database
def search_user_db(username: str):
    if username in users_db:
        return UserDB(**users_db[username])


# Search user in the simulated database
def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])


# Validate and decode JWT token
async def auth_user(token: str = Depends(oauth2)):

    exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                              detail="Invalid authentication credentials",
                              headers={"WWW-Authenticate": "Bearer"})

    try:
        username = jwt.decode(token, SECRET, algorithms=[ALGORITHM]).get("sub")
        if username is None:
            raise exception

    except jwt.PyJWTError:
        raise exception

    return search_user(username)


# Get the current user from the token
async def current_user(user: User = Depends(auth_user)):
    
    if user.disabled:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Inactive user")
    return user


# Login endpoint to authenticate user and return JWT token
@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):

    user = search_user_db(form.username)

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username")

    if not crypt.verify(form.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password")

    access_token = {
        "sub": user.username,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_DURATION)
    }

    return {"access_token": jwt.encode(access_token, SECRET, algorithm=ALGORITHM), "token_type": "bearer"}


# Endpoint to get current user info
@router.get("/users/me")
async def me(user: User = Depends(current_user)):
    return user