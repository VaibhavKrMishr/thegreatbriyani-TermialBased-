import json
import os
from config import DATA_FILE, RECIPES_FILE

class DataManager:
    def __init__(self):
        self.load_data()

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            # Load default recipes from separate file if they exist
            recipes = []
            if os.path.exists(RECIPES_FILE):
                with open(RECIPES_FILE, 'r') as f:
                    recipes = json.load(f)
            
            initial_data = {
                "recipes": recipes,
                "orders": [],
                "revenue": 0
            }
            with open(DATA_FILE, 'w') as f:
                json.dump(initial_data, f, indent=4)
            self.data = initial_data
        else:
            with open(DATA_FILE, 'r') as f:
                self.data = json.load(f)

    def save_data(self):
        with open(DATA_FILE, 'w') as f:
            json.dump(self.data, f, indent=4)

    def get_recipes(self):
        return self.data['recipes']

    def add_order(self, order_details):
        self.data['orders'].append(order_details)
        self.data['revenue'] += order_details['total']
        
        # Update Popularity based on servings sold
        for item in order_details['items']:
            for recipe in self.data['recipes']:
                if recipe['name'] == item['name']:
                    recipe['popularity'] = recipe.get('popularity', 0) + item['qty']
        
        self.save_data()
