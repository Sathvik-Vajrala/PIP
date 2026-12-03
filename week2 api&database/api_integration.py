from fastapi import FastAPI
from models import product, ProductUpdate
from database_crud import sessionlocal, engine
import database_models

database_models.Base.metadata.create_all(bind=engine)

app=FastAPI()

@app.get("/")
def greet():
    return "hi started" 

products=[
    product(id=1,name="nothing",description="mobile",price=30000,quantity=3),
    product(id=2,name="nothing 2",description="mobile",price=40000,quantity=5)
]

@app.get("/products")
def get_products():
    return products

@app.get("/product/{id}")
def get_products_id(id:int):
    for product in products:
        if product.id==id:
            return product
    return "product not found"

@app.post("/product")
def add_products(product:product):
    products.append(product)
    return product


@app.put("/product")
def update_products(id:int, product:product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return "product updated sucessfully"

    return "product not found"

@app.delete("/product")
def delete_products(id:int,product:product):
    for i in range(len(products)):
        if products[i].id==id:
            del(products[i])
            return "product deleted sucessfully"

    return "product not found"

@app.patch("/product")
def patch_product(id: int, product_update: ProductUpdate):
    update_data = product_update.model_dump(exclude_unset=True)
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = products[i].model_copy(update=update_data)
            return products[i]
    return "product not found"