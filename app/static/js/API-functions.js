// send request item deletion the formatted id (id=_41)
const requestItemDeletion = async (ingredient_id) => {
    try {
        const response = await fetch(`/inventory/delete/${ingredient_id.slice(1)}`);
        let data = await response.json();
    
        return data
    }
    catch(error) {
        console.error(error, `There was an error with deleting item ${ingredient_id}`);
        return
    }
}

const requestAddToShoppingList = async (ingredient_id) => {
    try {
        const response = await fetch('/add_shopping_items', {
            method: "POST",
            body: JSON.stringify({
                items: [ingredient_id.slice(1)],
            }),
            headers: {
                "Content-Type": "application/json"
            },
            redirect: "manual"
        })

        
        const data = await response.json()
        
        
        if (data.success) {
            console.log("Shopping list successfully updated!");
            return true;
        } else {
            console.error(error, "Request failed:", response.status);
            return false;
        }
    }
    catch (error) {
        console.error(error, "Error sending shopping list");
        return false;
    }
}

const requestDeleteFromShoppingList = async (ingredient_id) => {
    try {
        const response = await fetch('/remove_shopping_item', {
            method: "POST",
            body: JSON.stringify({
                ingredient_id: ingredient_id.slice(1),
            }),
            headers: {
                "Content-Type": "application/json"
            },
            redirect: "manual"
        })

        
        const data = await response.json()
        
        if (data.success) {
            console.log(`Shopping list successfully updated. ID = ${ingredient_id} was deleted`);
            return true;
        } else {
            console.error(error, "Request failed:", response.status);
            return false;
        }
    }
    catch (error) {
        console.error(error, "Error sending shopping list")
        return false;
    }
}


export {
    requestItemDeletion,
    requestAddToShoppingList,
    requestDeleteFromShoppingList
}