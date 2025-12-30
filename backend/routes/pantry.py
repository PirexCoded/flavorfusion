from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from backend.models import PantryItem, Ingredient, Recipe
from backend.database import db
from backend.services.recommendation_engine import RecommendationEngine

pantry_bp = Blueprint('pantry', __name__, url_prefix='/pantry')

@pantry_bp.route('/')
def list_pantry():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user_id = session['user_id']
    pantry_items = PantryItem.query.filter_by(user_id=user_id).all()
    all_ingredients = Ingredient.query.all()
    
    # Get suggestions
    rec_engine = RecommendationEngine()
    suggestions = rec_engine.get_recommendations(user_id)
    
    return render_template('pantry/list.html', pantry_items=pantry_items, all_ingredients=all_ingredients, suggestions=suggestions)

@pantry_bp.route('/add', methods=['POST'])
def add_item():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user_id = session['user_id']
    ingredient_name = request.form.get('ingredient_name') # User types name or selects
    ingredient_id = request.form.get('ingredient_id')
    quantity = request.form.get('quantity')
    unit = request.form.get('unit')
    
    if not ingredient_id and ingredient_name:
        # Check if exists or create
        ing = Ingredient.query.filter_by(name=ingredient_name).first()
        if not ing:
            ing = Ingredient(name=ingredient_name, default_unit=unit)
            db.session.add(ing)
            db.session.commit()
        ingredient_id = ing.ingredient_id
    
    if ingredient_id:
        # Check if already in pantry
        existing = PantryItem.query.filter_by(user_id=user_id, ingredient_id=ingredient_id).first()
        if existing:
            existing.quantity += float(quantity)
        else:
            new_item = PantryItem(user_id=user_id, ingredient_id=ingredient_id, quantity=quantity, unit=unit)
            db.session.add(new_item)
        db.session.commit()
        flash('Item added to pantry', 'success')
        
    return redirect(url_for('pantry.list_pantry'))

@pantry_bp.route('/delete/<int:item_id>', methods=['POST'])
def delete_item(item_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    item = PantryItem.query.get_or_404(item_id)
    if item.user_id != session['user_id']:
        flash('Unauthorized', 'danger')
        return redirect(url_for('pantry.list_pantry'))
        
    db.session.delete(item)
    db.session.commit()
    flash('Item removed', 'success')
    return redirect(url_for('pantry.list_pantry'))
