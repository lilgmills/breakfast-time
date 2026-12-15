from html import escape
from flask import jsonify
from .data_helpers import append_csv_file, write_to_file
from .data_helpers import _max_id


def preprocess_name(new_ingredient_name):
    return escape(new_ingredient_name).strip()

def unique_name(new_ingredient_name, ingredients):
    for ingredient in ingredients:
        if new_ingredient_name.lower() == ingredient["ingredient_id"].lower().strip():
            return False
    return True

def duplicate_response():
    return jsonify({
        "success":False,
        "message":"User submitted a duplicate name"
        }), 200
    
    
def success_response(new_id, new_ingredient_name):
    return jsonify({
        "success":True,
        "new_id":new_id,
        "message":"{} was inserted into inventory".format(new_ingredient_name)
        }), 200
    
    
def add_new_item_to_csv(new_id, new_ingredient_name, in_inventory):
    fieldnames = ["ingredient_id","ingredient_name","in_inventory"]
    new_record = {"ingredient_id":new_id,
                    "ingredient_name":new_ingredient_name,
                    "in_inventory":in_inventory}
    append_csv_file("ingredient.csv", fieldnames, new_record)
    
def auto_increment_max_id():
    auto_id = int(_max_id()) + 1
    new_id = str(auto_id)
    write_to_file("max_id.csv",["max_id"], [{"max_id" : "max_id"}],[{"max_id" : new_id}])
    return new_id