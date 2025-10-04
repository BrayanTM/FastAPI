### FastAPI Main Application ###


# import FastAPI, users, products
from fastapi import FastAPI
from routers import users, products, jwt_auth_users, basic_auth_users
# import StaticFiles to serve static files
from fastapi.staticfiles import StaticFiles


# Create the FastAPI application
app = FastAPI()


# Include the user and product routers
app.include_router(users.router)
app.include_router(products.router)
app.include_router(jwt_auth_users.router)
app.include_router(basic_auth_users.router)


# Serve static files from the "static" directory
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return 'Hola FastAPI!'


@app.get("/url")
async def url():
    return {"url_curso": "https://mouredev.com/python"}

