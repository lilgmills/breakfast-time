from.data_helpers import *

def get_ingredients_for(breakfast_id, breakfast_ingredients, ingredients):    
    ingredient_lookup = id_lookup(ingredients, "ingredient_id")
    selected_breakfast_ingredients = select_by_breakfast_from_breakfast_ingredients(breakfast_id, breakfast_ingredients)
    
    required_ingredients = []
    optional_ingredient_groups = {}
    
    for breakfast_ingredient in selected_breakfast_ingredients:
        ingredient_id = breakfast_ingredient["ingredient_id"]
        ingredient = get_from(ingredient_id, ingredient_lookup)
        
        if breakfast_ingredient["optional_group"]:
            if breakfast_ingredient["optional_group"] in optional_ingredient_groups:
                optional_ingredient_groups[breakfast_ingredient["optional_group"]].append(ingredient)
            else:
                optional_ingredient_groups[breakfast_ingredient["optional_group"]] = [ingredient]
        else:
            required_ingredients.append(ingredient)
    
    return {
        "required_ingredients":required_ingredients,
        "optional_ingredient_groups":optional_ingredient_groups
    }
    

def get_breakfasts_for(breakfasts, breakfast_ingredients, ingredient_id):
    select_breakfasts = select_breakfast_ingredients_by_ingredient(ingredient_id, breakfast_ingredients)
    breakfast_lookup = id_lookup(breakfasts, "breakfast_id")
    
    required_breakfasts = []
    optional_breakfasts = []
    
    for breakfast_ingredient in select_breakfasts:
        id = breakfast_ingredient["breakfast_id"]
        breakfast = get_from(id, breakfast_lookup)
        optional_breakfasts.append(breakfast) if breakfast_ingredient["optional_group"] else required_breakfasts.append(breakfast)           
    return required_breakfasts, optional_breakfasts