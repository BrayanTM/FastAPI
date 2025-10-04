### FastAPI User Management API

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter(prefix="/users",
                   tags=["users"],
                   responses={404: {"message": "User not found"}})


class User(BaseModel):
    id: int
    name: str
    surname: str
    age: int
    url: str


users_list = [User(id=1, name="John", surname="Doe", age=30, url="https://example.com/johndoe"),
              User(id=2, name="Jane", surname="Doe", age=25, url="https://example.com/janedoe"),
              User(id=3, name="Alice", surname="Smith", age=28, url="https://example.com/alicesmith")]


@router.get("/usersjson")
async def users_json():
    return [{"name": "John", "surname": "Doe", "age": 30, "url": "https://example.com/johndoe"},
            {"name": "Jane", "surname": "Doe", "age": 25, "url": "https://example.com/janedoe"}, 
            {"name": "Alice", "surname": "Smith", "age": 28, "url": "https://example.com/alicesmith"}]

@router.get("/")
async def users():
    return users_list


# Path Parameter
@router.get("/{id}")
async def user(id: int):
    return serch_user(id)


# Query Parameter
@router.get("/")
async def user(id: int):
    return serch_user(id)


# Create a new user
@router.post("/", response_model=User, status_code=201)
async def user(user: User):
    if type(serch_user(user.id)) == User:
        raise HTTPException(status_code=204, detail="User already exists")
    
    users_list.append(user)
    return user


# Update a user
@router.put("/")
async def user(user: User):

    found = False

    for index, saved_user in enumerate(users_list):
        if saved_user.id == user.id:
            users_list[index] = user
            found = True

    if not found:
        raise HTTPException(status_code=404, detail="User not found")
    else:
        return user


# Delete a user
@router.delete("/{id}")
async def user(id: int):
    found = False

    for index, saved_user in enumerate(users_list):
        if saved_user.id == id:
            del users_list[index]
            found = True

    if not found:
        raise HTTPException(status_code=404, detail="User not found")
    else:
        return {"message": "User deleted successfully"}


# Helper function to search user by id
def serch_user(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except IndexError:
        return {"message": "User not found"}

