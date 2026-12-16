

from app.main import main
from flask import Flask, render_template, request, jsonify

from .json_response import *

from .required_logic import find_breakfasts_missing_ingredients
from .data_helpers import *
from .data_helpers import _breakfasts, _breakfast_ingredients, _ingredients, _shopping_list

from .create_ingredient_data import *

from .read_breakfast_ingredients_data import *

from .update_ingredient_data import *
from .update_shopping_list_data import *

from .delete_ingredient_data import *

@main.route('/')
def index():
    results = find_breakfasts_missing_ingredients(_breakfasts(), _breakfast_ingredients(), _ingredients())
    return render_template("index.html", **results)

@main.route('/menu')
def menu():
    return render_template("menu.html", **{"breakfasts": _breakfasts()})

# view a breakfast's recipe on its own page
@main.route('/menu/<breakfast_id>')
def breakfast(breakfast_id):
    breakfast_ingredients = _breakfast_ingredients()
    ingredients = _ingredients()
    breakfasts = _breakfasts()
    
    ingredients_for_breakfast = get_ingredients_for(breakfast_id, breakfast_ingredients, ingredients)
    
    required_ingredients = ingredients_for_breakfast["required_ingredients"]
    optional_ingredient_groups = ingredients_for_breakfast["optional_ingredient_groups"]
    
    breakfast_lookup = id_lookup(breakfasts, "breakfast_id")
    this_breakfast = get_from(breakfast_id, breakfast_lookup)
    return render_template("breakfast.html", **{
        "breakfast":this_breakfast,
        "required_ingredients":required_ingredients,
        "optional_ingredient_groups":optional_ingredient_groups})

@main.route("/inventory")
def inventory():
    ingredients = load_csv_data("ingredient.csv")
    
    on_shopping_list_ids = [item["ingredient_id"] for item in load_csv_data("shopping_list.csv")]
    print(on_shopping_list_ids)
    ingredients_with_shopping_flag = [{
        "ingredient_id":ingredient["ingredient_id"],
        "ingredient_name":ingredient["ingredient_name"],
        "on_shopping_list":ingredient["ingredient_id"] in on_shopping_list_ids,
        "in_inventory":ingredient["in_inventory"]
    } for ingredient in ingredients]
    
    return render_template("inventory.html", **{"ingredients":ingredients_with_shopping_flag})

@main.route("/inventory/duplicates", methods=["POST"])
def check_for_duplicates():
    ingredients = _ingredients()
    new_name = request.get_json()["name"]
    
    for ingredient in ingredients:
        if new_name.lower() == ingredient["ingredient_name"].lower():
            return {"valid": False}
    return {"valid": True}


# toggle an ingredient's in_inventory value
@main.route("/inventory/<ingredient_id>")
def toggle_inventory(ingredient_id):
    ingredients = _ingredients()
    lookup = id_lookup(ingredients, "ingredient_id")
    id = ingredient_id
    
    ingredient = get_from(id, lookup)
    name = ingredient["ingredient_name"]
    in_inventory = ingredient["in_inventory"]
    
    #this changes ingredients in-memory as a side effect
    update_inventory_for(id, ingredients)
    
    #this writes the new updated ingredients data to the file
    if(not update_inventory_data(ingredients)):
        return update_ingredient_data_fail_response(name, id)
    
    return update_ingredient_data_success_response(name, id, in_inventory)
    
@main.route("/inventory/create", methods=['POST'])
def create_new_ingredient():
    requested_name = request.get_json()["ingredient_name"]
    in_inventory = request.get_json()["in_inventory"]
    new_ingredient_name = preprocess_name(requested_name)
    
    new_id = auto_increment_max_id()
    
    try:
        add_new_item_to_csv(new_id, new_ingredient_name, in_inventory)
        return create_ingredient_data_success_response(new_id, new_ingredient_name)
    except:
        return create_ingredient_data_fail_response(new_id, new_ingredient_name)
    
@main.route("/inventory/delete/<ingredient_id>")
def delete_ingredient(ingredient_id):
    ingredients = _ingredients()
    ingredient_lookup = id_lookup(ingredients, "ingredient_id")
    if not ingredient_exists(ingredient_id, ingredient_lookup):
        print("Error message: we could not find {}".format(ingredient_id))
        return delete_ingredient_data_not_found_response(ingredient_id)  
    breakfast_ingredients = _breakfast_ingredients()
    shopping_list = _shopping_list()
    
    ingredient_name = get_from(ingredient_id, ingredient_lookup)["ingredient_name"]
    success = delete_ingredient_data(ingredient_id, breakfast_ingredients, ingredients, shopping_list)
    
    if(not success):
        return delete_ingredient_data_failure_response(ingredient_id, ingredient_name)
        
    return delete_ingredient_data_success_response(ingredient_id, ingredient_name)
    

@main.route("/shopping")
def shopping():
    shopping_list = load_csv_data("shopping_list.csv")
    ingredients = load_csv_data("ingredient.csv")
    
    ingredient_lookup = {
        ingredient["ingredient_id"] : ingredient for ingredient in ingredients
    }
    
    shopping_list_ingredients = [ingredient_lookup[shopping_item["ingredient_id"]] for shopping_item in shopping_list]
    
    return render_template("shopping.html",
                           **{"shopping_list": shopping_list_ingredients})

# put a new ingredient on the shopping list by its id
@main.route('/add_shopping_items', methods=['POST'])
def add_to_shopping_list():
    data = request.get_json()
    new_shopping_items = data.get("items", [])
    shopping_list = _shopping_list()
    if not add_these_to_shopping_list(new_shopping_items, shopping_list):
        return update_shopping_list_data_failure_response()
    return update_shopping_list_data_success_response()
    
@main.route('/remove_shopping_item', methods=['POST'])
def remove_from_shopping_list():
    data = request.get_json()
    # "" is the default value for getting ingredient_id
    remove_shopping_item_id = data.get("ingredient_id", "")
    
    shopping_list = [row["ingredient_id"] for row in load_csv_data("shopping_list.csv")]
    
    response = {
        "success": False,
        "message": "Could not find ID = {}".format(remove_shopping_item_id)    
    }
    
    if remove_shopping_item_id in shopping_list:
        try:
            with open(get_path_to_csv_file("shopping_list.csv"), mode="w", newline="", encoding="utf-8") as file:
                rows = [{"ingredient_id":id} for id in shopping_list if remove_shopping_item_id != id]
                fieldnames = ["ingredient_id"]
                writer = csv.DictWriter(file, fieldnames)
                header_row = [{"ingredient_id":"ingredient_id"}]
                writer.writerows(header_row + rows)
                
                response["success"] = True
                response["message"] = "Item {} was successfully deleted".format(remove_shopping_item_id)
        except:
            response["message"] = "There was an error trying to delete item {}".format(remove_shopping_item_id)
    
    return jsonify(response), 200

# Returns the names of breakfasts that use a particular ingredient
@main.route("/ingredients/from/<ingredient_id>")
def get_breakfasts_that_use(ingredient_id):    
    breakfasts = _breakfasts()
    breakfast_ingredients = _breakfast_ingredients()
    required_breakfasts, optional_breakfasts = get_breakfasts_for(breakfasts, breakfast_ingredients, ingredient_id)
    return read_breakfast_ingredients_data_success_response(required_breakfasts, optional_breakfasts)