from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title='Product API')
products = {}
next_id = 1

class ProductIn(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)

@app.post('/products', status_code=201)
def create_product(product: ProductIn):
    global next_id
    item = {'id': next_id, **product.model_dump()}
    products[next_id] = item
    next_id += 1
    return item

@app.get('/products/{product_id}')
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    return products[product_id]

@app.put('/products/{product_id}')
def update_product(product_id: int, product: ProductIn):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    products[product_id] = {'id': product_id, **product.model_dump()}
    return products[product_id]

@app.delete('/products/{product_id}', status_code=204)
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    del products[product_id]
