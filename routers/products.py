### FastAPI Product Management API ###

from fastapi import APIRouter


router = APIRouter(prefix="/products",
                   tags=["products"],
                   responses={404: {"message": "Product not found"}})


products_list = [{"name": "Product 1", "price": 10.99, "is_offer": False},
                 {"name": "Product 2", "price": 23.50, "is_offer": True},
                 {"name": "Product 3", "price": 5.75, "is_offer": False}]


@router.get("/")
async def products():
    return products_list


@router.get("/{id}")
async def products(id: int):
    return products_list[id]