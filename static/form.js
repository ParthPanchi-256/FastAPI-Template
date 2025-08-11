const form = document.getElementById("myForm");
const output = document.getElementById("output");
form.addEventListener("submit",async (event)=>{
    event.preventDefault();
    const formData = new FormData(form);
    const response = await fetch("/api/",{
        method:"POST",
        body:formData
    });
    if(response.ok){
        const data = await response.json();
        output.textContent = JSON.stringify(data,null,2);

    }else{
        output.textContent = `Error: ${response.status}`;
    }
});