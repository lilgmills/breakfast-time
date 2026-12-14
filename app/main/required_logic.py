from .data_helpers import select_by_breakfast_from_breakfast_ingredients
from .data_helpers import ingredient_lookup, get_ingredient


def is_missing_ingredients(breakfast, breakfast_ingredients, ingredients):
    lookup = ingredient_lookup(ingredients)
    breakfast_info = {
        "id": breakfast["breakfast_id"],
        "has_required_ingredients":True,
        "required_ingredients_missing":[],
        "optional_groups_missing_all":{},
        "missing_optional_group_ingredients":[]
    }
    
    selected_ingredients = select_by_breakfast_from_breakfast_ingredients(breakfast_info["id"], breakfast_ingredients)
    
    for breakfast_ingredient in selected_ingredients:
        ingredient = get_ingredient(breakfast_ingredient["ingredient_id"], lookup)
        if not ingredient["in_inventory"] and not breakfast_ingredient["optional_group"]:
            breakfast_info["has_required_ingredients"] = False
            breakfast_info["required_ingredients_missing"].append(ingredient)
    for breakfast_ingredient in selected_ingredients:
        ingredient = get_ingredient(breakfast_ingredient["ingredient_id"], lookup) # DATA
                
        if breakfast_ingredient["optional_group"]:
            group_num = breakfast_ingredient["optional_group"]
            if group_num in breakfast_info["optional_groups_missing_all"]:
                if ingredient["in_inventory"]:
                    breakfast_info["optional_groups_missing_all"][group_num] = False
            else:
                if not ingredient["in_inventory"]:
                    breakfast_info["optional_groups_missing_all"][group_num] = True
                else: breakfast_info["optional_groups_missing_all"][group_num] = False
                
    for optional_group_num, missing in breakfast_info["optional_groups_missing_all"].items():
        if(missing):
            ingredients_list = []
            for breakfast_ingredient in selected_ingredients:
                if breakfast_ingredient["optional_group"] and breakfast_ingredient["optional_group"] == optional_group_num:
                    ingredient = get_ingredient(breakfast_ingredient["ingredient_id"], lookup)
                    ingredients_list.append(ingredient)
        
            breakfast_info["missing_optional_group_ingredients"].append({"optional_group_num": optional_group_num, "ingredients_list": ingredients_list})
    
    return breakfast_info

def find_breakfasts_missing_ingredients(breakfasts, breakfast_ingredients, ingredients):
    results = {
        "complete_breakfasts":[],
        "breakfasts_missing_ingredients":[]
    }
    
    for breakfast in breakfasts:
        breakfast_info = is_missing_ingredients(breakfast, breakfast_ingredients, ingredients)
        has_optional_ingredients = all(not _ for _ in list(breakfast_info["optional_groups_missing_all"].values()))
        if breakfast_info["has_required_ingredients"] and has_optional_ingredients: results["complete_breakfasts"].append(breakfast)
        else:
            missing_report = {
                "breakfast": breakfast,
                "required_ingredients_missing":breakfast_info["required_ingredients_missing"],
                "missing_optional_group_ingredients":breakfast_info["missing_optional_group_ingredients"]
            }
            results["breakfasts_missing_ingredients"].append(missing_report)
    
    return results