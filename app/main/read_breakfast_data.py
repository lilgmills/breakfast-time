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
    
    
    