from fastapi import FastAPI
from model import Product

web = FastAPI()

data = FastAPI()


@data.get("/")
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


@web.post("/product")
def add_products(product: Product):
    product_list.append(product)
    return product


@web.put("/product")
def update_products(id: int, product: Product):
    for i in range(len(product_list)):
        if product_list[i].id == id:
            product_list[i] = product
            return "product added successfully"

    return "No product found"


@web.delete("/product")
def delete_products(id: int):
    for i in range(len(product_list)):
        if product_list[i].id == id:
            del product_list[i]
            return "Product deleted Successfully"

    return "No product found"
