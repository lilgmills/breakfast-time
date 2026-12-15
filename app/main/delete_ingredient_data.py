from .data_helpers import id_lookup
from .data_helpers import get_path_to_csv_file, write_to_file
from flask import jsonify


def ingredient_exists(ingredient_id, lookup):
    return str(ingredient_id in lookup)
     
def delete_ingredient_data(ingredient_id, breakfast_ingredients, ingredients, shopping_list):    
    shopping_list_lookup = [item["ingredient_id"] for item in shopping_list]
    rewrite_shopping_list = str(ingredient_id) in shopping_list_lookup
    rewrite_rows = [{"ingredient_id":id} for id in shopping_list_lookup if id != ingredient_id]
    
    rewrite_breakfast_csv = [breakfast_ingredient for breakfast_ingredient in breakfast_ingredients if breakfast_ingredient["ingredient_id"] != ingredient_id]
    
    rows = [ingredient for ingredient in ingredients if ingredient["ingredient_id"] != str(ingredient_id)]
    
    for row in rows:
        row["in_inventory"] = 1 if row["in_inventory"] else 0
    
    try:
        
        ingredients_fieldnames = ["ingredient_id","ingredient_name","in_inventory"]
        ingredients_header_row = [ {name : name for name in ingredients_fieldnames} ]
        ingredients_rows = rows
        write_to_file("ingredient.csv", ingredients_fieldnames, ingredients_header_row, ingredients_rows)
        
        breakfast_ingredients_fieldnames = ["breakfast_id","ingredient_id","optional_group"]
        breakfast_ingredients_header_row = [ {name : name for name in breakfast_ingredients_fieldnames} ]
        breakfast_ingredients_rows = rewrite_breakfast_csv
        write_to_file("breakfast_ingredient.csv", breakfast_ingredients_fieldnames, breakfast_ingredients_header_row, breakfast_ingredients_rows)
            
        if rewrite_shopping_list:
            write_to_file("shopping_list.csv", ["ingredient_id"], [{"ingredient_id": "ingredient_id"}], rewrite_rows)
                
        return True
    except:
        return False

def not_found_response(ingredient_id):
    return jsonify({
        "success": False,
        "message": "ID = {} was not found and could not be deleted".format(ingredient_id)
    })
    
def success_response(ingredient_id, ingredient_name):
    return jsonify({
        "success": True,
        "message": "ID = {} deleted ({})".format(ingredient_id, ingredient_name)
    })
    
def failure_response(ingredient_id, ingredient_name):
    return jsonify({
        "success": False,
        "message": "Error occured. ID = {} was not deleted ({})".format(ingredient_id, ingredient_name)
    })