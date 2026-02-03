from fastapi import FastAPI
from model import Product

web = FastAPI()


@web.get("/")
def greet():
    return {"message": "Hi, Welcome to this page"}


product_list = [
    Product(id=1, name="Phone", description="Low budget Phone", cost=10000),
    Product(id=2, name="Laptop", description="Gaming Laptop", cost=24000),
]


@web.get("/products")
def get_products():
    return product_list


@web.get("/product/{id}")
def get_product_id(id: int):
    for product in product_list:
        if product.id == id:
            return product

    return "product Not found"
