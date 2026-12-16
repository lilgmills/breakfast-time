import os
import csv
from flask import current_app

def get_path_to_csv_file(f_name):   
    return os.path.join(
        current_app.instance_path,
        f_name
)

def read_csv_file(filename):
    with open(filename, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        rows = list(reader)
                
        # in_inventory is converted to a Boolean when it is read, but it is a string 0/1 when saved
        if "in_inventory" in reader.fieldnames:
            for row in rows:
                row["in_inventory"] = row["in_inventory"].strip() == '1'
                
        return rows
    
def append_csv_file(f_name, fieldnames, record):
    
    #get_path_to_csv assumes that csv is in the "instance" folder
    filename = get_path_to_csv_file(f_name)
    needs_newline = False
    
    with open(filename, mode='rb') as file:
        file.seek(-1, os.SEEK_END)
        last_char = file.read(1)
        if last_char not in (b'\n', b'\r'):
            needs_newline = True
        
    with open(filename, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames)
        
        if needs_newline:
            file.write('\n')
            
        writer.writerow(record)
    return
        
    
def load_csv_data(f_name):
    return read_csv_file(get_path_to_csv_file(f_name))

def write_to_file(filename, fieldnames, header_row, rows):
    with open(get_path_to_csv_file(filename), mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames)
        writer.writerows(header_row + rows)

def _breakfasts(): return load_csv_data("breakfast.csv")
def _ingredients(): return load_csv_data("ingredient.csv")
def _breakfast_ingredients(): return load_csv_data("breakfast_ingredient.csv")
def _shopping_list(): return load_csv_data("shopping_list.csv")

def select_by_breakfast_from_breakfast_ingredients(breakfast_id, breakfast_ingredients): return [_ for _ in breakfast_ingredients if _["breakfast_id"] == breakfast_id] # DATA/BUSINESS mix
def select_breakfast_ingredients_by_ingredient(id, breakfast_ingredients): return [breakfast_ingredient for breakfast_ingredient in breakfast_ingredients if breakfast_ingredient["ingredient_id"]==id]

def id_lookup(items, attribute): return {
    item[attribute] : item for item in items
}

def get_from(id, lookup): return lookup[id]

def _max_id():
    return load_csv_data("max_id.csv")[0]["max_id"]