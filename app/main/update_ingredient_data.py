from .data_helpers import write_to_file


def update_inventory_data(ingredients):
    fieldnames = ["ingredient_id","ingredient_name","in_inventory"]
    header_row = [{name: name for name in fieldnames}]
    rows = ingredients
    try:
        write_to_file("ingredient.csv", fieldnames, header_row, rows)
        return True
    except:
        return False
    
    
def update_inventory_for(id, ingredients):
    for ingredient in ingredients:
        this_in_inventory = ingredient["in_inventory"]
        this_id = ingredient["ingredient_id"]
        
        ingredient["in_inventory"] = "0" if not this_in_inventory else "1"
        if this_id == id:
            ingredient["in_inventory"] = "0" if ingredient["in_inventory"] == "1" else "1"
    return