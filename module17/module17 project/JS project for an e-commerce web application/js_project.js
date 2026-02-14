const buttons = document.getElementsByTagName("button");

function updateTotal(){
    const basePrice = 1299;
    const memoryCost = parseInt(document.getElementById("memory-cost").textContent);
    const storageCost = parseInt(document.getElementById("storage-cost").textContent);
    const deliveryCost = parseInt(document.getElementById("delivery-cost").textContent);
    return basePrice + memoryCost + storageCost + deliveryCost;
}

for (let i = 0; i<buttons.length; i++){
    buttons[i].addEventListener("click",function(){
        if(buttons[i].id === "8gb-memory"){
            customizationPrice("memory-cost", 0)
        }
        else if(buttons[i].id === "16gb-memory"){
            customizationPrice("memory-cost", 50)
        }
        else if(buttons[i].id === "256gb-storage"){
            customizationPrice("storage-cost", 0)
        }
        else if(buttons[i].id === "512gb-storage"){
            customizationPrice("storage-cost", 100)
        }
        else if(buttons[i].id === "1tb-storage"){
            customizationPrice("storage-cost", 150)
        }
        else if(buttons[i].id === "late-delivery"){
            customizationPrice("delivery-cost", 0)
        }
        else if(buttons[i].id === "early-delivery"){
            customizationPrice("delivery-cost", 20)
        }
        else{
            promo_code()
        }

    });
}



function customizationPrice(id, cost){
    const id_name = document.getElementById(id);
    id_name.textContent = cost;
    const price_of_all = updateTotal()
    const total_price = document.getElementById("total-price");
    total_price.textContent = price_of_all
    return total_price;
}
 function promo_code(){
    const promo = document.getElementById('input-field').value;
    const total_cost = document.getElementById("total-price").textContent;//1599
    if(promo == 'Ostad'){
        const Total_Price =parseInt(total_cost-(total_cost*10)/100);
        const total_price_all = document.getElementById('user-payment');
        total_price_all.textContent = Total_Price;
    }


 }