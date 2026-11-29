
const Api = `http://127.0.0.1:8000/`

async function get_product() {
   try {
    const respons = await fetch(`${Api}get_product`);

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

async function get_sales() {
    try {
        const respons = await fetch(`${Api}sales_item`)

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


async function get_purchase() {
    try {
        const respons = await fetch(`${Api}purchase_item`);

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


// product.html js 

async function product() {
    const respons =  await fetch(`${Api}get_product`);
    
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

    const respons = await fetch(`${Api}product/${item.id}`, {
        method: "DELETE"
    });

    });

    

    product_table.appendChild(row);

    
}


}

product()


// cat js 

async function categories() {
    const respons =  await fetch(`${Api}get_categories`);
    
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

    const respons = await fetch(`${Api}categories/${item.id}`, {
        method: "DELETE"
    });

    });

    

    product_table.appendChild(row);

    
}


}

categories()


// supplier js


async function supplier() {
    const respons =  await fetch(`${Api}view_supplier`);
    
    if(!respons.ok){
        throw new Error("Faild to fecth Product data")
    }

    const data = await respons.json();

    console.log(data);

    const product_table = document.querySelector(".supplier_table");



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

    const respons = await fetch(`${Api}supplier/${item.id}`, {
        method: "DELETE"
    });

    });

    

    product_table.appendChild(row);

    
}


}

supplier()


// purchase item 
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

        const data = respons.json()
            
        } catch (error) {
            Showmessage(error.message||"purchase api not fecth")
        }
                
    })
}



purchaseItem()