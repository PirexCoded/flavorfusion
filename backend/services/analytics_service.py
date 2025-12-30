from backend.models import Recipe, User, MealPlan, PantryItem

class AnalyticsService:
    def get_dashboard_counts(self):
        return {
            'total_users': User.query.count(),
            'total_recipes': Recipe.query.count(),
            'total_meal_plans': MealPlan.query.count(),
            'total_pantry_items': PantryItem.query.count()
        }
    
    def get_recipe_stats(self):
        # Placeholder for more complex analytics
        # In a real app, we'd track views in a separate table
        return Recipe.query.limit(5).all()
