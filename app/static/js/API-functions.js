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

export {
    requestItemDeletion
}