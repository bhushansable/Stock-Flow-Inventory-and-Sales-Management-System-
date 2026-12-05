
from Backend.main import register_user , verify_user  ,get_categories  ,get_customer  ,get_product  ,get_supplier ,sales_item , view_sales_item ,  delete_product ,purchase_item ,view_purchase_item  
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





@app.get("/view_supplier")
def view_supplier(user_id: int):
    return get_supplier(user_id)




class Customer(BaseModel):
    user_id: int
    name: str
    address: str
    phone_no: int





@app.get("/view_customer")
def view_customer(user_id: int):
    return get_customer(user_id)


     



class Product(BaseModel):
    user_id: int
    product_name: str
    price: int
    qty: int
    selling_price: int
    buying_price: int
    categories_id: int




@app.get("/get_product")
def view_product(user_id: int):
    return get_product(user_id)




@app.delete("/product/{product_id}")
def delete_product_id(product_id: int, user_id: int):
    deactivated = delete_product(product_id, user_id)

    if not deactivated:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {"message": "Product deactivated successfully"}



class Categories(BaseModel):
    user_id: int
    categories_name: str





@app.get("/get_categories")
def get__categories(user_id: int):
    details = get_categories(user_id)

    return [
        {
            "id": row["id"],
            "categories": row["categories_name"]
        }
        for row in details
    ]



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
    return view_purchase_item(user_id)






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
    return view_sales_item(user_id)



