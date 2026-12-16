from flask import jsonify

# CREATE
def create_ingredient_data_success_response(new_id, new_ingredient_name):
    return jsonify({
        "success":True,
        "new_id":new_id,
        "message":"{} was inserted into inventory".format(new_ingredient_name)
        }), 200
    
def create_ingredient_data_fail_response(new_id, new_ingredient_name):
    return jsonify({
        "success":False,
        "new_id":new_id,
        "message":"{} could not be inserted into inventory (ID = {})".format(new_ingredient_name. new_id)
        }), 200   


# READ
def read_breakfast_ingredients_data_success_response(required_breakfasts, optional_breakfasts):
    return jsonify({        
        "success": True,
        "breakfasts": 
            {
                "required_for": required_breakfasts,
                "optional_for": optional_breakfasts}
            }), 200


# UPDATE  
def update_ingredient_data_success_response(name, id, in_inventory):
    message = "Inventory for {} updated to '{}'. (ingredient_id = {})".format(name,
                                                                                "Yes" if in_inventory == 1 else "No",
                                                                                id)
    return jsonify({
            "success":True,
            "message": message
        }), 200
    
def update_ingredient_data_fail_response(name, id):
    message = "Inventory for {} could not be udpated. (ingredient_id = {})".format(name, id)
    return jsonify({
            "success":False,
            "message": message
        }), 200

def update_shopping_list_data_failure_response():
    return jsonify({
        "success":False,
        "message": "Error updating shopping list."
    }), 200
    
def update_shopping_list_data_success_response():
    return jsonify({
        "success":True,
        "message": "Shopping list updated"
    }), 200    


# DELETE
def delete_ingredient_data_not_found_response(ingredient_id):
    return jsonify({
        "success": False,
        "message": "ID = {} was not found and could not be deleted".format(ingredient_id)
    })
    
def delete_ingredient_data_success_response(ingredient_id, ingredient_name):
    return jsonify({
        "success": True,
        "message": "ID = {} deleted ({})".format(ingredient_id, ingredient_name)
    })
    
def delete_ingredient_data_failure_response(ingredient_id, ingredient_name):
    return jsonify({
        "success": False,
        "message": "Error occured. ID = {} was not deleted ({})".format(ingredient_id, ingredient_name)
    })