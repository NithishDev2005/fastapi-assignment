from fastapi import FastAPI

app = FastAPI()

# Product list
products = [
    {"id":1,"name":"Wireless Mouse","price":799,"category":"Electronics","in_stock":True},
    {"id":2,"name":"Notebook","price":99,"category":"Stationery","in_stock":True},
    {"id":3,"name":"Pen Set","price":49,"category":"Stationery","in_stock":True},
    {"id":4,"name":"USB Cable","price":199,"category":"Electronics","in_stock":False},
    {"id":5,"name":"Laptop Stand","price":1299,"category":"Electronics","in_stock":True},
    {"id":6,"name":"Mechanical Keyboard","price":2499,"category":"Electronics","in_stock":True},
    {"id":7,"name":"Webcam","price":1899,"category":"Electronics","in_stock":False}
]

# Q1
@app.get("/products")
def get_products():
    return {"products":products,"total":len(products)}

# Q2
@app.get("/products/category/{category_name}")
def get_by_category(category_name: str):
    pass

# Q3
@app.get("/products/instock")
def get_instock():
    pass

# Q4
@app.get("/store/summary")
def store_summary():
    pass

# Q5
@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    pass