import os
import sys
from dotenv import load_dotenv

load_dotenv()

# Add the parent directory to sys.path to allow imports from 'backend' package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask
from backend.config import Config
from backend.database import db
from backend.models import User, Recipe, Ingredient, RecipeIngredient, MealPlan, MealPlanRecipe, PantryItem

def create_app():
    app = Flask(__name__, 
                template_folder='../frontend/templates',
                static_folder='../frontend/static')
    app.config.from_object(Config)
    
    db.init_app(app)
    
    from backend.routes import auth_bp, user_bp, admin_bp, recipes_bp, pantry_bp, meal_plans_bp, analytics_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(recipes_bp)
    app.register_blueprint(pantry_bp)
    app.register_blueprint(meal_plans_bp)
    app.register_blueprint(analytics_bp)
    
    @app.route('/')
    def index():
        from flask import render_template
        return render_template('index.html')
        
    return app

app = create_app()

def seed_data():
    with app.app_context():
        db.create_all()
        
        if User.query.first():
            print("Database already seeded.")
            return

        print("Seeding database...")
        
        # Users
        admin = User(username='admin', email='admin@flavorfusion.com', role='admin')
        admin.set_password('admin123')
        
        users = [admin]
        for i in range(1, 6):
            u = User(username=f'user{i}', email=f'user{i}@example.com')
            u.set_password('password')
            users.append(u)
        
        db.session.add_all(users)
        db.session.commit()
        
        # Ingredients
        ingredients_data = [
            ('Maize Flour', 'Grains', 'cups'), ('Collard Greens', 'Produce', 'bunches'), ('Beef', 'Meat', 'kg'),
            ('Rice', 'Grains', 'cups'), ('Onions', 'Produce', 'count'), ('Tomatoes', 'Produce', 'count'),
            ('Cooking Oil', 'Pantry', 'tbsp'), ('Salt', 'Pantry', 'tsp'), ('Goat Meat', 'Meat', 'kg'),
            ('Potatoes', 'Produce', 'kg'), ('Green Bananas', 'Produce', 'count'), ('Beans', 'Pantry', 'cups'),
            ('Maize (Corn)', 'Produce', 'cups'), ('Coconut Milk', 'Pantry', 'cups'), ('Wheat Flour', 'Grains', 'cups'),
            ('Mung Beans', 'Pantry', 'cups'), ('Chicken', 'Meat', 'kg'), ('Fish', 'Seafood', 'whole'),
            ('Coriander', 'Produce', 'bunches'), ('Garlic', 'Produce', 'cloves'), ('Ginger', 'Produce', 'inch'),
            ('Chili', 'Produce', 'count'), ('Lemon', 'Produce', 'count'), ('Curry Powder', 'Pantry', 'tbsp'),
            ('Turmeric', 'Pantry', 'tsp'), ('Cumin', 'Pantry', 'tsp'), ('Cardamom', 'Pantry', 'tsp'),
            ('Cinnamon', 'Pantry', 'stick'), ('Black Pepper', 'Pantry', 'tsp')
        ]
        
        ingredients = []
        for name, cat, unit in ingredients_data:
            ing = Ingredient(name=name, category=cat, default_unit=unit)
            ingredients.append(ing)
        db.session.add_all(ingredients)
        db.session.commit()
        
        # Recipes (Kenyan & Popular) - Updated Images (Wikimedia Commons)
        recipes_data = [
            ('Ugali', 'The classic Kenyan staple cornmeal porridge.', 'Boil water. Add maize flour gradually while stirring until thick and smooth. Shape into a mound.', 5, 15, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Ugali.jpg'),
            ('Sukuma Wiki', 'Sautéed collard greens with onions and tomatoes.', 'Fry onions and tomatoes. Add chopped collard greens and spices. Simmer until tender.', 10, 15, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Ugali_%26_Sukuma_Wiki.jpg'),
            ('Nyama Choma', 'Roasted goat meat skewers.', 'Marinate goat meat with salt and oil. Grill over charcoal until tender. Serve with Kachumbari.', 20, 60, 6, 'https://commons.wikimedia.org/wiki/Special:FilePath/Nyama_Choma.jpg'),
            ('Kachumbari', 'Fresh tomato and onion salad.', 'Dice tomatoes, onions, and chili. Toss with coriander and lemon juice.', 10, 0, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Kachumbari.jpg'),
            ('Beef Pilau', 'Spiced rice with beef.', 'Brown beef and onions. Add garlic, ginger, pilau masala. Add rice and water. Cook until fluffy.', 20, 40, 6, 'https://commons.wikimedia.org/wiki/Special:FilePath/Pilau_Rice_(Mixed_Spiced_Rice)_%26_Beef.jpg'),
            ('Chapati', 'Soft layered flatbread.', 'Knead flour, water, and oil. Roll out, apply oil, roll again. pan-fry until golden.', 30, 30, 8, 'https://commons.wikimedia.org/wiki/Special:FilePath/Chapati_flat_bread.JPG'),
            ('Githeri', 'Maize and bean stew.', 'Boil maize and beans until soft. Fry with onions, tomatoes, and potatoes.', 10, 90, 6, 'https://commons.wikimedia.org/wiki/Special:FilePath/Githeri_with_avocado.jpg'),
            ('Mukimo', 'Mashed potatoes with greens and maize.', 'Boil potatoes, pumpkin leaves, and maize. Mash together until smooth.', 20, 30, 5, 'https://commons.wikimedia.org/wiki/Special:FilePath/Mukimo_mix.jpg'),
            ('Matoke', 'Plantain stew.', 'Peel green bananas. Cook with onions, tomatoes, and beef in a rich sauce.', 15, 30, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Matoke_and_Chicken.jpg'),
            ('Kuku Paka', 'Chicken in coconut curry.', 'Grill chicken. Simmer in a spiced coconut milk sauce.', 20, 40, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Chicken_curry.jpg'),
            ('Mandazi', 'Swahili coconut doughnuts.', 'Mix flour, sugar, coconut milk, and cardamom. Deep fry until golden.', 20, 20, 10, 'https://commons.wikimedia.org/wiki/Special:FilePath/Mandazi.jpg'),
            ('Ndengu', 'Mung bean stew.', 'Boil mung beans. Fry with onions, tomatoes, and curry powder. Serve with chapati.', 10, 40, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Endengu_2.jpg'),
            ('Samaki wa Kupaka', 'Grilled fish with coconut sauce.', 'Marinate fish with tamarind. Grill. Top with thick coconut sauce.', 20, 30, 2, 'https://commons.wikimedia.org/wiki/Special:FilePath/Grilled_fish.jpg'),
            ('Mutura', 'Kenyan african sausage.', 'Stuffed tripe sausage grilled over charcoal.', 30, 60, 10, 'https://commons.wikimedia.org/wiki/Special:FilePath/Mutura.jpg'),
            ('Bhajia', 'Battered fried potatoes.', 'Slice potatoes. Dip in spiced gram flour batter. Deep fry.', 15, 20, 4, 'https://commons.wikimedia.org/wiki/Special:FilePath/Bhajia.jpg'),
        ]
        
        recipes = []
        for name, desc, instr, prep, cook, serv, img in recipes_data:
            r = Recipe(name=name, description=desc, instructions=instr, 
                       prep_time_minutes=prep, cook_time_minutes=cook, servings=serv, image_url=img)
            recipes.append(r)
        db.session.add_all(recipes)
        db.session.commit()
        
        # Recipe Ingredients Mapping
        ri_data = [
            (recipes[0], ingredients[0], 2, 'cups'), # Ugali: Maize Flour
            (recipes[1], ingredients[1], 1, 'bunch'), (recipes[1], ingredients[4], 1, 'count'), (recipes[1], ingredients[5], 2, 'count'), # Sukuma Wiki
            (recipes[2], ingredients[8], 1, 'kg'), (recipes[2], ingredients[7], 1, 'tsp'), # Nyama Choma
            (recipes[3], ingredients[5], 3, 'count'), (recipes[3], ingredients[4], 1, 'count'), (recipes[3], ingredients[18], 1, 'bunch'), (recipes[3], ingredients[22], 1, 'count'), # Kachumbari
            (recipes[4], ingredients[2], 0.5, 'kg'), (recipes[4], ingredients[3], 2, 'cups'), (recipes[4], ingredients[26], 1, 'tsp'), (recipes[4], ingredients[27], 1, 'stick'), # Pilau
            (recipes[5], ingredients[14], 3, 'cups'), (recipes[5], ingredients[6], 2, 'tbsp'), # Chapati
            (recipes[6], ingredients[12], 2, 'cups'), (recipes[6], ingredients[11], 1, 'cups'), (recipes[6], ingredients[9], 2, 'count'), # Githeri
            (recipes[7], ingredients[9], 1, 'kg'), (recipes[7], ingredients[12], 1, 'cup'), # Mukimo
            (recipes[8], ingredients[10], 6, 'count'), (recipes[8], ingredients[2], 0.5, 'kg'), # Matoke
            (recipes[9], ingredients[16], 1, 'kg'), (recipes[9], ingredients[13], 2, 'cups'), (recipes[9], ingredients[23], 1, 'tbsp'), # Kuku Paka
            (recipes[10], ingredients[14], 2, 'cups'), (recipes[10], ingredients[13], 1, 'cup'), (recipes[10], ingredients[26], 0.5, 'tsp'), # Mandazi
            (recipes[11], ingredients[15], 2, 'cups'), (recipes[11], ingredients[23], 1, 'tbsp'), # Ndengu
            (recipes[12], ingredients[17], 2, 'whole'), (recipes[12], ingredients[13], 1, 'cup'), # Samaki
            (recipes[14], ingredients[9], 4, 'count'), (recipes[14], ingredients[18], 1, 'bunch'), # Bhajia
        ]
        
        for r, i, q, u in ri_data:
            db.session.add(RecipeIngredient(recipe_id=r.recipe_id, ingredient_id=i.ingredient_id, quantity=q, unit=u))
        db.session.commit()
        
        # Meal Plans
        from datetime import date, timedelta
        today = date.today()
        
        mp1 = MealPlan(user_id=users[1].user_id, plan_name='Kenyan Week', start_date=today, end_date=today + timedelta(days=6))
        db.session.add(mp1)
        db.session.commit()
        
        db.session.add(MealPlanRecipe(meal_plan_id=mp1.meal_plan_id, recipe_id=recipes[5].recipe_id, meal_type='breakfast', plan_date=today)) # Chapati
        db.session.add(MealPlanRecipe(meal_plan_id=mp1.meal_plan_id, recipe_id=recipes[0].recipe_id, meal_type='lunch', plan_date=today)) # Ugali
        db.session.add(MealPlanRecipe(meal_plan_id=mp1.meal_plan_id, recipe_id=recipes[1].recipe_id, meal_type='lunch', plan_date=today)) # Sukuma
        db.session.add(MealPlanRecipe(meal_plan_id=mp1.meal_plan_id, recipe_id=recipes[4].recipe_id, meal_type='dinner', plan_date=today)) # Pilau
        db.session.commit()
        
        print("Seeding complete!")

if __name__ == '__main__':
    seed_data()
    app.run(debug=True, port=5000)
