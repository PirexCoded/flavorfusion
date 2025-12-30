from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from backend.models import Recipe, Ingredient, RecipeIngredient
from backend.database import db

recipes_bp = Blueprint('recipes', __name__, url_prefix='/recipes')

@recipes_bp.route('/')
def list_recipes():
    search = request.args.get('search', '')
    if search:
        recipes = Recipe.query.filter(Recipe.name.ilike(f'%{search}%')).all()
    else:
        recipes = Recipe.query.all()
    return render_template('recipes/list.html', recipes=recipes, search=search)

@recipes_bp.route('/ai-suggestions')
def ai_suggestions():
    from backend.services.ai_service import AIService
    from flask import jsonify
    
    service = AIService()
    suggestions = service.get_suggestions(count=6)
    return jsonify(suggestions)

@recipes_bp.route('/<int:recipe_id>')
def view_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    return render_template('recipes/view.html', recipe=recipe)

@recipes_bp.route('/add', methods=['GET', 'POST'])
def add_recipe():
    if 'user_id' not in session: # Allow users to add recipes too? Prompt implies admin CRUD but also "Users can View...". Usually admins manage global recipes. Let's assume admin or maybe any user for now, but strict req says "Admin can: Add recipe". Let's restrict to admin for safety based on "Admin can" section, but usually apps let users add too. I'll stick to Admin for Add/Edit/Delete as per "Recipe Management (CRUD) Admin can..." section.
        flash('Login required', 'warning')
        return redirect(url_for('auth.login'))
    
    if session.get('role') != 'admin':
        flash('Admin access required to add recipes', 'danger')
        return redirect(url_for('recipes.list_recipes'))

    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        instructions = request.form.get('instructions')
        prep_time = request.form.get('prep_time')
        cook_time = request.form.get('cook_time')
        servings = request.form.get('servings')
        image_url = request.form.get('image_url')
        
        new_recipe = Recipe(
            name=name, description=description, instructions=instructions,
            prep_time_minutes=prep_time, cook_time_minutes=cook_time,
            servings=servings, image_url=image_url
        )
        db.session.add(new_recipe)
        db.session.commit()
        
        # Handle ingredients (simplified for this prompt: comma separated IDs or names? 
        # The prompt says "Add ingredients (multiple)". I'll implement a simple text parser or just basic form for now to keep it runnable without complex JS.)
        # Ideally this would be a dynamic form. I'll assume the user adds ingredients in a separate step or I'll parse a simple text format.
        # Let's do a simple redirect to view where they can "manage ingredients" if I had more time, 
        # but for "Add ingredients (multiple)" in one go, I'll try to parse a text area "Ingredient:Qty:Unit" per line.
        
        ing_data = request.form.get('ingredients_text') # Format: Name:Qty:Unit
        if ing_data:
            for line in ing_data.split('\n'):
                parts = line.strip().split(':')
                if len(parts) >= 1:
                    ing_name = parts[0].strip()
                    qty = float(parts[1]) if len(parts) > 1 else 1.0
                    unit = parts[2].strip() if len(parts) > 2 else 'unit'
                    
                    # Find or create ingredient
                    ing = Ingredient.query.filter_by(name=ing_name).first()
                    if not ing:
                        ing = Ingredient(name=ing_name, default_unit=unit)
                        db.session.add(ing)
                        db.session.commit()
                    
                    ri = RecipeIngredient(recipe_id=new_recipe.recipe_id, ingredient_id=ing.ingredient_id, quantity=qty, unit=unit)
                    db.session.add(ri)
            db.session.commit()

        flash('Recipe added successfully', 'success')
        return redirect(url_for('recipes.list_recipes'))
        
    return render_template('recipes/add.html')

@recipes_bp.route('/edit/<int:recipe_id>', methods=['GET', 'POST'])
def edit_recipe(recipe_id):
    if session.get('role') != 'admin':
        flash('Admin access required', 'danger')
        return redirect(url_for('recipes.list_recipes'))
        
    recipe = Recipe.query.get_or_404(recipe_id)
    
    if request.method == 'POST':
        recipe.name = request.form.get('name')
        recipe.description = request.form.get('description')
        recipe.instructions = request.form.get('instructions')
        recipe.prep_time_minutes = request.form.get('prep_time')
        recipe.cook_time_minutes = request.form.get('cook_time')
        recipe.servings = request.form.get('servings')
        recipe.image_url = request.form.get('image_url')
        
        db.session.commit()
        flash('Recipe updated', 'success')
        return redirect(url_for('recipes.view_recipe', recipe_id=recipe.recipe_id))
        
    return render_template('recipes/edit.html', recipe=recipe)

@recipes_bp.route('/delete/<int:recipe_id>', methods=['POST'])
def delete_recipe(recipe_id):
    if session.get('role') != 'admin':
        flash('Admin access required', 'danger')
        return redirect(url_for('recipes.list_recipes'))
        
    recipe = Recipe.query.get_or_404(recipe_id)
    db.session.delete(recipe)
    db.session.commit()
    flash('Recipe deleted', 'success')
    return redirect(url_for('recipes.list_recipes'))
