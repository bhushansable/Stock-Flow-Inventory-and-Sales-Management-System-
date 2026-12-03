
from Backend.main import register_user , verify_user  ,get_categories  ,get_customer  ,get_product  ,get_supplier ,sales_item , view_sales_item , delete_supplier , delete_customer , delete_product , delete_categories , delete_sales_item ,purchase_item ,view_purchase_item  ,delete_purchase_item 
from fastapi import FastAPI,HTTPException 
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return{
        "Welcome stock-Flow"
    }

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ 
    "http://127.0.0.1:5500",
    "http://localhost:5500",],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Register(BaseModel):
    name : str 
    email : str
    password : str


@app.post("/register")
def register(user : Register):
   detiles =  register_user(
        user.name,
        user.email,
        user.password
    )

   return{
        "register successfull"
    }



class Login(BaseModel):
    email : str
    password : str


@app.post("/login")
def login(user : Login):
   detiles =  verify_user(
        user.email,
        user.password
    )

   if not detiles:
        raise HTTPException(
             status_code=401,
             detail="ivalide email or password"
        )

   return detiles


class Supplier(BaseModel):
    user_id: int
    name: str
    email: str
    address: str
    phone_no: int


@app.post("/supplier")
def supplider(user: Supplier):
    add_supplier(
        user.user_id,
        user.name,
        user.email,
        user.address,
        user.phone_no
    )
    return {"message": "Supplier added successfully"}


@app.get("/view_supplier")
def view_supplier(user_id: int):
    details = get_supplier(user_id)

    result = []

    for row in details:
        result.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "address": row[3],
            "phone_no": row[4]
        })

    return result


@app.delete("/supplier/{supplier_id}")
def delete_supplier_(supplier_id: int, user_id: int):
    deleted = delete_supplier(supplier_id, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Supplier not found")

    return {"message": "Supplier deleted successfully"}



class Customer(BaseModel):
    user_id: int
    name: str
    address: str
    phone_no: int


@app.post("/customer")
def customer(user: Customer):
    add_customer(
        user.user_id,
        user.name,
        user.address,
        user.phone_no
    )

    return {"message": "Customer added successfully"}


@app.get("/view_customer")
def view_customer(user_id: int):
    details = get_customer(user_id)

    result = []

    for row in details:
        result.append({
            "id": row[0],
            "name": row[1],
            "address": row[2],
            "phone_no": row[3]
        })

    return result


@app.delete("/customer/{customer_id}")
def customer_delete(customer_id: int, user_id: int):
    deleted = delete_customer(customer_id, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found")

    return {"message": "Customer deleted successfully"}

     



class Product(BaseModel):
    user_id: int
    product_name: str
    price: int
    qty: int
    selling_price: int
    buying_price: int
    categories_id: int


@app.post("/product")
def product(user: Product):
    add_product(
        user.user_id,
        user.product_name,
        user.price,
        user.qty,
        user.selling_price,
        user.buying_price,
        user.categories_id
    )

    return {"message": "Product added successfully"}


@app.get("/get_product")
def view_product(user_id: int):
    result = get_product(user_id)

    products = []

    for row in result:
        products.append({
            "id": row[0],
            "product_name": row[1],
            "price": row[2],
            "qty": row[3],
            "selling_price": row[4],
            "buying_price": row[5],
            "category_name": row[6]
        })

    return products


@app.delete("/product/{product_id}")
def delete_product_id(product_id: int, user_id: int):
    deleted = delete_product(product_id, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")

    return {"message": "Product deleted successfully"}



class Categories(BaseModel):
    user_id: int
    categories_name: str


@app.post("/categories")
def categories(user: Categories):
    add_categories(
        user.user_id,
        user.categories_name
    )

    return {"message": "Category added successfully"}


@app.get("/get_categories")
def get__categories(user_id: int):
    details = get_categories(user_id)

    result = []

    for row in details:
        result.append({
            "id": row[0],
            "categories": row[1]
        })

    return result


@app.delete("/categories/{categories_id}")
def delete_categories_id(categories_id: int, user_id: int):
    deleted = delete_categories(categories_id, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Category not found")

    return {"message": "Category deleted successfully"}



class Purchase_item(BaseModel):
    user_id: int
    name: str
    email: str
    address: str
    phone_no: int
    categories_name: str
    product_name: str
    price: int
    purchase_date: str
    qty: int
    unit_cost: int


@app.post("/purchase_item")
def add_purchase_item(user: Purchase_item):

    purchase_item(
        user.user_id,
        user.name,
        user.email,
        user.address,
        user.phone_no,
        user.categories_name,
        user.product_name,
        user.price,
        user.purchase_date,
        user.qty,
        user.unit_cost
    )

    return {"message": "Purchase added successfully"}


@app.get("/purchase_item")
def get_purchase_item(user_id: int):

    result = view_purchase_item(user_id)

    products = []

    for row in result:
        products.append({
            "purchase_id": row[0],
            "supplier": row[1],
            "product": row[2],
            "purchase_date": row[3],
            "quantity": row[4],
            "unit_cost": row[5],
            "subtotal": row[6]
        })

    return products


@app.delete("/purchase_item/{purchase_item_id}")
def purchase_item_delete(purchase_item_id: int, user_id: int):

    deleted = delete_purchase_item(purchase_item_id, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Purchase not found")

    return {"message": "Purchase deleted successfully"}



class Sales_iteam(BaseModel):
    user_id: int
    name: str
    address: str
    phone_no: int
    product_name: str
    sale_date: str
    qty: int
    trascation_method: str


@app.post("/sales_item")
def add_sales_item(user: Sales_iteam):

    result = sales_item(
        user.user_id,
        user.name,
        user.address,
        user.phone_no,
        user.product_name,
        user.sale_date,
        user.qty,
        user.trascation_method
    )

    return {"message": result}


@app.get("/sales_item")
def get_sales_item(user_id: int):

    result = view_sales_item(user_id)

    products = []

    for row in result:
        products.append({
            "sales_id": row[0],
            "customer_name": row[1],
            "customer_address": row[2],
            "customer_phone_no": row[3],
            "product": row[4],
            "sale_date": row[5],
            "quantity": row[6],
            "unit_cost": row[7],
            "subtotal": row[8],
            "trascation_method": row[9]
        })

    return products


@app.delete("/sales_item/{sales_item_id}")
def sales_item_delete(sales_item_id: int, user_id: int):

    deleted = delete_sales_item(sales_item_id, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Sale not found")

    return {"message": "Sales item deleted successfully"}

