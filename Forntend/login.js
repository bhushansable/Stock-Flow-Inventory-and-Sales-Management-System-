const Api = `http://127.0.0.1:8000/`

const login_tab = document.getElementById("login_tab");
const register_tab = document.getElementById("register_tab");
const delete_btn = document.getElementById("Delete_but");

const login_from = document.getElementById("login_form");
const register_form = document.getElementById("register_form");

login_tab.addEventListener("click",function(){

    login_from.hidden = false;
    register_form.hidden = true;
    delete_btn.hidden = false;

    login_tab.classList.add("active");
    register_tab.classList.remove("active");
})

register_tab.addEventListener("click",function(){

    login_from.hidden = true;
    register_form.hidden = false;
    delete_btn.hidden = true;

    login_tab.classList.remove("active");
    register_tab.classList.add("active");
})


register_form.addEventListener("submit",async function (event) {
    event.preventDefault()

    const name = document.getElementById("register_name").value.trim();
    const email = document.getElementById("register_email").value.trim();
    const password = document.getElementById("register_password").value;

    try {
        const respons = await fetch(`${Api}register`,{
        method : "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            name,
            email,
            password
        })
    })

    if(!respons.ok){
        throw new Error("Fecth not working")
    }

    const data = await respons.json();

    register_form.reset()
    showmessage("Registerion succfully")

    } catch (error) {
        showmessage(error.message||"api not fecth")
    }  
})

login_from.addEventListener("submit",async function (event) {
    event.preventDefault()

    const email = document.getElementById("login_email").value.trim();
    const password = document.getElementById("login_password").value;

    try {
        const respons = await fetch(`${Api}login`,{
            method : "POST",
            headers:{
                "Content-Type":"application/json"
            },
            body:JSON.stringify({
                email,
                password
            })
        })

        if(!respons.ok){
            throw new Error("Cannot conncet to server")
        }

        const data = await respons.json();

        const userID = data.id;

        if (userID == null) {
         throw new Error("User ID missing from login response.");
        }
         
        sessionStorage.setItem("userID",String(userID))
        window.location.href = "dashboard.html";

    } catch (error) {
        showmessage(error.message||"api not fecth") 
    }
})