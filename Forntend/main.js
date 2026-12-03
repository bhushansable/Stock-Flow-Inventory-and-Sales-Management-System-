
// This main javascript file is used to fetch data from the backend API and display it on the frontend. It also handles form submissions for adding new products, categories, suppliers, and purchase items.


// API base URL
const Api = `http://127.0.0.1:8000/`

const userID = Number(sessionStorage.getItem("userID"));

if (!userID) {
    window.location.href = "login.html";
}


// Function to fetch product data
async function get_product() {
   try {
    const respons = await fetch(`${Api}get_product?user_id=${userID}`);

    if(!respons.ok){
        throw new Error("Faild to fecth Product Data")
    }

    const data  = await respons.json()

    let product_count = 0

    if (Array.isArray(data) && data.length > 0 && typeof data[0] === "object") {
    product_count = data.length;
    }

    const count = document.getElementById("product_count");

    count.textContent = product_count


    
   } catch (error) {
    Showmessage(error.message || "Faild to fecth product data")
   } 
    
}

get_product()


// Function to fetch sales data
async function get_sales() {
    try {
        const respons = await fetch(`${Api}sales_item?user_id=${userID}`);  

        if(!respons.ok){
        throw new Error("Faild to fecth Product Data")
    }

        const data = await respons.json()

        let sales_count = 0
        
        for(let sale of data){
            sales_count = sales_count + sale.subtotal;
        }

        const count = document.getElementById("sales_count");

        count.textContent = `${sales_count}Rs`

        
        
    } catch (error) {
        Showmessage(error.message || "Faild to fecth sales data");
    }
}

get_sales()


// Function to fetch purchase data
async function get_purchase() {
    try {
        const respons = await fetch(`${Api}purchase_item?user_id=${userID}`);

        if(!respons.ok){
            throw new Error("Faild to fecth purchase data ")
        }

        const data = await respons.json();

        let purchase_count = 0;

        for(let purchase of data){
            purchase_count = purchase_count + purchase.subtotal;
        }

        const count = document.getElementById("purchase_count")

        count.textContent =`${purchase_count}Rs`


    } catch (error) {
        Showmessage(error.message || "Faild to fecth purchase data")
    }
    
}

get_purchase()


// Function to fetch product data and display it in a table

async function product() {
    const respons =  await fetch(`${Api}get_product?user_id=${userID}`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const product_table = document.querySelector(".product_table");



    for (let item of data) {
    const row = document.createElement("div");

    row.className = "product_row";

    row.innerHTML = `
        <p>${item.product_name}</p>
        <p>${item.qty}</p>
        <p>${item.selling_price} Rs</p>
        <div class="action">
            <button class="delete_btn" type="button">Delete</button>
        </div>
    `;

    const delete_btn = row.querySelector(".delete_btn");

    delete_btn.addEventListener("click", async function(event) {
    event.preventDefault();

    const respons = await fetch(`${Api}product/${item.id}?user_id=${userID}`, {
        method: "DELETE"
    });

    });

    

    product_table.appendChild(row);

    
}


}

product()


// Function to fetch category data and display it in a table

async function categories() {
    const respons =  await fetch(`${Api}get_categories?user_id=${userID}`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const product_table = document.querySelector(".categories_table");



    for (let item of data) {
    const row = document.createElement("div");

    row.className = "categories_row";

    row.innerHTML = `
        <p>${item.categories}</p>
        <div class="action">
            <button class="delete_btn" type="button">Delete</button>
        </div>
    `;

    const delete_btn = row.querySelector(".delete_btn");

    delete_btn.addEventListener("click", async function(event) {
    event.preventDefault();

    const respons = await fetch(`${Api}categories/${item.id}?user_id=${userID}`, {
        method: "DELETE"
    });

    });

    

    product_table.appendChild(row);

    
}


}

categories()


// Function to fetch supplier data and display it in a table


async function supplier() {
    const respons =  await fetch(`${Api}view_supplier?user_id=${userID}`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const supplier_table = document.querySelector(".supplier_table");



    for (let item of data) {
    const row = document.createElement("div");

    row.className = "supplier_row";

    row.innerHTML = `
        <p>${item.name}</p>
        <p>${item.email}</p>
        <p>${item.address}</p>
        <p>${item.phone_no}</p>
        <div class="action">
            <button class="delete_btn" type="button">Delete</button>
        </div>
    `;

    const delete_btn = row.querySelector(".delete_btn");

    delete_btn.addEventListener("click", async function(event) {
    event.preventDefault();

    const respons = await fetch(`${Api}supplier/${item.id}?user_id=${userID}`, {
        method: "DELETE"
    });

    });

    

    supplier_table.appendChild(row);

    
}


}

supplier()

// get customer on display

async function customer() {
    const respons =  await fetch(`${Api}view_customer?user_id=${userID}`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const customer_table = document.querySelector(".customer_table");



    for (let item of data) {
    const row = document.createElement("div");

    row.className = "customer_row";

    row.innerHTML = `
        <p>${item.name}</p>
        <p>${item.address}</p>
        <p>${item.phone_no}</p>
        <div class="action">
            <button class="delete_btn" type="button">Delete</button>
        </div>
    `;

    const delete_btn = row.querySelector(".delete_btn");

    delete_btn.addEventListener("click", async function(event) {
    event.preventDefault();

    const respons = await fetch(`${Api}customer/${item.id}?user_id=${userID}`, {
        method: "DELETE"
    });

    });

    

    customer_table.appendChild(row);

    
}


}

customer()


// Function to fetch purchase item data
// 

async function purchaseItem() {
    const purchase_data_from = document.getElementById("purchase_item");

    purchase_data_from.addEventListener("submit",async function (event) {
        event.preventDefault()

        const supplier_name = document.getElementById("purchase_item_supplier_name").value.trim();
        const supplier_email = document.getElementById("purchase_item_supplier_email").value.trim();
        const supplier_address = document.getElementById("purchase_item_supplier_address").value.trim();
        const supplier_phone_no = document.getElementById("purchase_item_supplier_phone_no").value.trim();
        const categories_name = document.getElementById("purchase_item_categories_name").value.trim();
        const product_name = document.getElementById("purchase_item_product_name").value.trim();
        const price = document.getElementById("purchase_item_product_price").value.trim();
        const purchase_date = document.getElementById("purchase_item_purchase_date").value.trim();
        const qty = document.getElementById("purchase_item_qty").value.trim();
        const unit_cost = document.getElementById("purchase_item_unit_cost").value.trim();

        try {

            const respons = await fetch(`${Api}purchase_item`,{
            method : "POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                "user_id": userID,
                "name" : supplier_name,
                "email": supplier_email,
                "address" : supplier_address,
                "phone_no" : supplier_phone_no,
                "categories_name" : categories_name,
                "product_name" : product_name,
                "price": price,
                "purchase_date" : purchase_date,
                "qty" : qty,
                "unit_cost" : unit_cost
            })
        })

        if(!respons.ok){
            throw new Error("Purchase api not fecth")
        }

        const data = await respons.json()
            
        } catch (error) {
            Showmessage(error.message||"purchase api not fecth")
        }
                
    })
}



purchaseItem()


async function purchase() {
    const respons =  await fetch(`${Api}purchase_item?user_id=${userID}`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const purchase_table = document.querySelector(".purchase_table");



    for (let item of data) {
    const row = document.createElement("div");

    row.className = "purchase_row";

    row.innerHTML = `
        <p>${item.purchase_id}</p>
        <p>${item.supplier}</p>
        <p>${item.product}</p>
        <p>${item.purchase_date}</p>
        <p>${item.quantity}</p>
        <p>${item.unit_cost}</p>
        <p>${item.subtotal}</p>
        <div class="action">
            <button class="delete_btn" type="button">Delete</button>
        </div>
    `;

    const delete_btn = row.querySelector(".delete_btn");

    delete_btn.addEventListener("click", async function(event) {
    event.preventDefault();

    const respons = await fetch(`${Api}purchase_item/${item.purchase_id}?user_id=${userID}`, {
        method: "DELETE"
    });

    });

    

    purchase_table.appendChild(row);

    
}


}

purchase()



// Function to fetch sales item data
// 

async function sale_item() {
    const sales_data_from = document.getElementById("sales_item");

    sales_data_from.addEventListener("submit",async function (event) {
        event.preventDefault()

        const customer_name = document.getElementById("sales_item_customer_name").value.trim();
        const customer_address = document.getElementById("sales_item_customer_address").value.trim();
        const customer_phone_no = document.getElementById("sales_item_customer_phone_no").value.trim();
        const product_name = document.getElementById("sales_item_product_name").value.trim();
        const sales_date = document.getElementById("sales_item_sale_date").value.trim();
        const qty = document.getElementById("sales_item_qty").value.trim();
        const trascation_method = document.getElementById("sales_item_trascation_method").value.trim();
           
        console.log({
                   customer_name,
                   customer_address,
                   customer_phone_no,
                   product_name,
                   sales_date,
                   qty,
                   trascation_method
               });

        try {

            const respons = await fetch(`${Api}sales_item`,{
            method : "POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                "user_id": userID,
                "name" : customer_name,
                "address" : customer_address,
                "phone_no" : customer_phone_no,
                "product_name" : product_name,
                "sale_date" : sales_date,
                "qty" : qty,
                "trascation_method" : trascation_method
            })
        })

        if(!respons.ok){
            throw new Error("sales api not fecth")
        }

        const data = await respons.json()
            
        } catch (error) {
            Showmessage(error.message||"sales api not fecth")
        }
                
    })
}



sale_item()



async function sales() {
    const respons =  await fetch(`${Api}sales_item?user_id=${userID}`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const sales_table = document.querySelector(".sales_table");



    for (let item of data) {
    const row = document.createElement("div");

    row.className = "sales_row";

    row.innerHTML = `
        <p>${item.sales_id}</p>
        <p>${item.customer_name}</p>
        <p>${item.customer_address}</p>
        <p>${item.customer_phone_no}</p>
        <p>${item.product}</p>
        <p>${item.sale_date}</p>
        <p>${item.quantity}</p>
        <p>${item.unit_cost}</p>
        <p>${item.subtotal}</p>
        <p>${item.trascation_method}</p>
        <div class="action">
            <button class="delete_btn" type="button">Delete</button>
        </div>
    `;

    const delete_btn = row.querySelector(".delete_btn");

    delete_btn.addEventListener("click", async function(event) {
    event.preventDefault();

    const respons = await fetch(`${Api}sales_item/${item.sales_id}?user_id=${userID}`, {
        method: "DELETE"
    });

    });

    

    sales_table.appendChild(row);

    
}


}

sales()

