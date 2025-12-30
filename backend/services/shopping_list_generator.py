from backend.models import MealPlan, MealPlanRecipe, RecipeIngredient, PantryItem
from collections import defaultdict

class ShoppingListGenerator:
    def generate(self, user_id, meal_plan_id):
        meal_plan = MealPlan.query.get(meal_plan_id)
        if not meal_plan or meal_plan.user_id != user_id:
            return None

        # 1. Aggregate ingredients from all recipes in the meal plan
        needed_ingredients = defaultdict(float) # ingredient_id -> quantity
        ingredient_details = {} # ingredient_id -> {name, unit}

        for mp_recipe in meal_plan.recipes:
            recipe = mp_recipe.recipe
            for ri in recipe.ingredients:
                needed_ingredients[ri.ingredient_id] += ri.quantity
                if ri.ingredient_id not in ingredient_details:
                    ingredient_details[ri.ingredient_id] = {
                        'name': ri.ingredient.name,
                        'unit': ri.unit,
                        'category': ri.ingredient.category
                    }

        # 2. Subtract what's in the pantry
        pantry_items = PantryItem.query.filter_by(user_id=user_id).all()
        for item in pantry_items:
            if item.ingredient_id in needed_ingredients:
                needed_ingredients[item.ingredient_id] -= item.quantity
        
        # 3. Format the list
        shopping_list = []
        for ing_id, qty in needed_ingredients.items():
            if qty > 0:
                details = ingredient_details[ing_id]
                shopping_list.append({
                    'name': details['name'],
                    'quantity': round(qty, 2),
                    'unit': details['unit'],
                    'category': details['category']
                })
        
        # Sort by category
        shopping_list.sort(key=lambda x: (x['category'] or 'Uncategorized', x['name']))
        
        return shopping_list
