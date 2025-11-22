from fastapi import FastAPI, HTTPException
from app.contants import products
from app.productmodel import ProductModel, ProductUpdate


app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello Bunny"}


@app.get("/products")
def get_all_products():
    return products


@app.get("/products/{product_slug}")
def get_one_product(product_slug: str):
    for product in products:
        if product.slug == product_slug:
            return product
        
    # If not found
    raise HTTPException(status_code=404, detail="Product not found.")

@app.post("/product")
def create_new_product(product : ProductModel):
    products.append(product)
    return product


@app.patch("/product/{product_id}")
def update_single_product(product_id: int, updated_data: ProductUpdate):
    for product in products:
        if product.id == product_id:
            data = updated_data.dict(exclude_unset=True)
            print(data)
            for key, value in data.items():
                # don't allow changing the product id through this endpoint
                if key == "id":
                    continue
                setattr(product, key, value)

            return product

    raise HTTPException(status_code=404, detail="Product not found")


        