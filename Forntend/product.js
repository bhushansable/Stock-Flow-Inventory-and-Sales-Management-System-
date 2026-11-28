const Api = `http://127.0.0.1:8000/`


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