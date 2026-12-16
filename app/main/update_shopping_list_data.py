from .data_helpers import append_csv_file

def add_these_to_shopping_list(new_shopping_items, shopping_list):
    new_shopping_items = list(set(new_shopping_items))    
    shopping_list = set([row["ingredient_id"] for row in shopping_list])

    try: 
        merge_write(new_shopping_items, shopping_list, "ingredient_id", "shopping_list.csv")
        return True
    except: 
        return False
    
def merge_write(list1, set1, attribute, filename):
    for value in list1:
        if value not in set1:
            record = {attribute: value}
            append_csv_file(filename, [attribute], record)
    