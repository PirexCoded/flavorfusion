from flask import Blueprint, render_template, session, redirect, url_for, request, flash, make_response
from backend.models import MealPlan, MealPlanRecipe, Recipe
from backend.database import db
from backend.services.shopping_list_generator import ShoppingListGenerator
from datetime import datetime

meal_plans_bp = Blueprint('meal_plans', __name__, url_prefix='/meal-plans')

@meal_plans_bp.route('/')
def list_plans():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    plans = MealPlan.query.filter_by(user_id=session['user_id']).order_by(MealPlan.start_date.desc()).all()
    return render_template('meal_plans/calendar.html', plans=plans)

@meal_plans_bp.route('/add', methods=['GET', 'POST'])
def add_plan():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    if request.method == 'POST':
        name = request.form.get('plan_name')
        start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date()
        end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date()
        
        new_plan = MealPlan(user_id=session['user_id'], plan_name=name, start_date=start_date, end_date=end_date)
        db.session.add(new_plan)
        db.session.commit()
        flash('Meal plan created', 'success')
        return redirect(url_for('meal_plans.view_plan', plan_id=new_plan.meal_plan_id))
        
    return render_template('meal_plans/add.html')

@meal_plans_bp.route('/<int:plan_id>')
def view_plan(plan_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    plan = MealPlan.query.get_or_404(plan_id)
    if plan.user_id != session['user_id']:
        flash('Unauthorized', 'danger')
        return redirect(url_for('meal_plans.list_plans'))
        
    recipes = Recipe.query.all() # For the add dropdown
    return render_template('meal_plans/view.html', plan=plan, all_recipes=recipes)

@meal_plans_bp.route('/<int:plan_id>/add-recipe', methods=['POST'])
def add_recipe_to_plan(plan_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    plan = MealPlan.query.get_or_404(plan_id)
    if plan.user_id != session['user_id']:
        return redirect(url_for('meal_plans.list_plans'))
        
    recipe_id = request.form.get('recipe_id')
    meal_type = request.form.get('meal_type')
    date_str = request.form.get('plan_date')
    plan_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    
    mp_recipe = MealPlanRecipe(meal_plan_id=plan.meal_plan_id, recipe_id=recipe_id, meal_type=meal_type, plan_date=plan_date)
    db.session.add(mp_recipe)
    db.session.commit()
    
    flash('Recipe added to plan', 'success')
    return redirect(url_for('meal_plans.view_plan', plan_id=plan_id))

@meal_plans_bp.route('/<int:plan_id>/delete-recipe/<int:mp_recipe_id>', methods=['POST'])
def delete_recipe_from_plan(plan_id, mp_recipe_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    mp_recipe = MealPlanRecipe.query.get_or_404(mp_recipe_id)
    if mp_recipe.meal_plan.user_id != session['user_id']:
        return redirect(url_for('meal_plans.list_plans'))
        
    db.session.delete(mp_recipe)
    db.session.commit()
    flash('Removed from plan', 'success')
    return redirect(url_for('meal_plans.view_plan', plan_id=plan_id))

@meal_plans_bp.route('/shopping-list/<int:plan_id>')
def view_shopping_list(plan_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    generator = ShoppingListGenerator()
    shopping_list = generator.generate(session['user_id'], plan_id)
    
    if shopping_list is None:
        flash('Error generating list', 'danger')
        return redirect(url_for('meal_plans.list_plans'))
        
    return render_template('meal_plans/shopping_list.html', shopping_list=shopping_list, plan_id=plan_id)

@meal_plans_bp.route('/shopping-list/download/<int:plan_id>')
def download_shopping_list(plan_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    generator = ShoppingListGenerator()
    shopping_list = generator.generate(session['user_id'], plan_id)
    
    # Generate simple text file for "PDF" (simplification as PDF lib might be heavy, but user asked for PDF. 
    # I'll do a text response with PDF headers or just a print view page. 
    # The prompt says "Download as PDF or view on page". I'll stick to "View on page" with a print button in the template for simplicity and robustness, 
    # or generate a simple text download.)
    
    # Generate PDF
    from fpdf import FPDF
    
    class PDF(FPDF):
        def header(self):
            self.set_font('Arial', 'B', 16)
            self.cell(0, 10, 'Flavor Fusion - Shopping List', 0, 1, 'C')
            self.ln(10)
            
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Group by category
    by_category = {}
    for item in shopping_list:
        cat = item['category'] or 'Uncategorized'
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(item)
        
    for cat, items in by_category.items():
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, cat, 0, 1)
        pdf.set_font("Arial", size=12)
        for item in items:
            pdf.cell(10) # Indent
            text = f"- {item['name']}: {item['quantity']} {item['unit']}"
            pdf.cell(0, 8, text, 0, 1)
        pdf.ln(5)

    response = make_response(pdf.output(dest='S').encode('latin-1'))
    response.headers['Content-Disposition'] = f'attachment; filename=shopping_list_{plan_id}.pdf'
    response.mimetype = 'application/pdf'
    return response
