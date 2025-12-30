from backend.models import Recipe, PantryItem, RecipeIngredient

class RecommendationEngine:
    def get_recommendations(self, user_id):
        # Simple rule-based recommendation
        # 1. Get user pantry items
        pantry_items = PantryItem.query.filter_by(user_id=user_id).all()
        pantry_ingredient_ids = {item.ingredient_id for item in pantry_items}
        
        if not pantry_ingredient_ids:
            # If pantry is empty, return random recipes or popular ones (here just first 10)
            return Recipe.query.limit(10).all()

        # 2. Score recipes based on ingredient overlap
        recipes = Recipe.query.all()
        scored_recipes = []

        for recipe in recipes:
            match_count = 0
            total_ingredients = len(recipe.ingredients)
            
            if total_ingredients == 0:
                continue

            for ri in recipe.ingredients:
                if ri.ingredient_id in pantry_ingredient_ids:
                    match_count += 1
            
            # Score is percentage of ingredients user has
            score = match_count / total_ingredients
            if score > 0:
                scored_recipes.append((recipe, score))
        
        # Sort by score desc
        scored_recipes.sort(key=lambda x: x[1], reverse=True)
        
        return [r[0] for r in scored_recipes[:10]]

    def get_personalized_recommendations(self, user_id):
        """
        Get recommendations based on user history/searches.
        For now, returns random recipes to simulate discovery.
        """
        import random
        all_recipes = Recipe.query.all()
        if not all_recipes:
            return []
        return random.sample(all_recipes, min(5, len(all_recipes)))
