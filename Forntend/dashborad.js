
const Api = `http://127.0.0.1:8000/`

async function get_product() {
   try {
    const respons = await fetch(`${Api}get_product`);

    if(!respons.ok){
        throw new Error("Faild to fecth Product Data")
    }

    const data  = await respons.json()

    const product_count = 0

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



