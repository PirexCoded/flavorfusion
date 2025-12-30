from flask import Blueprint, render_template, session, redirect, url_for, request, flash, make_response
from backend.models import User, Recipe, Ingredient, RecipeIngredient
from backend.database import db
from backend.services.analytics_service import AnalyticsService
from fpdf import FPDF
import datetime

admin_bp = Blueprint('admin', __name__, url_prefix='/dashboard/admin')

def login_required_admin(f):
    def wrapper(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 'admin':
            flash('Admin access required', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@admin_bp.route('/')
@login_required_admin
def dashboard():
    analytics = AnalyticsService()
    counts = analytics.get_dashboard_counts()
    users = User.query.all()
    return render_template('dashboards/admin_dashboard.html', counts=counts, users=users)

@admin_bp.route('/users/edit/<int:user_id>', methods=['POST'])
@login_required_admin
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    user.username = request.form.get('username')
    user.email = request.form.get('email')
    user.role = request.form.get('role')
    db.session.commit()
    flash('User updated', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required_admin
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash('User deleted', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/report')
@login_required_admin
def generate_report():
    analytics = AnalyticsService()
    counts = analytics.get_dashboard_counts()
    users = User.query.all()
    recipes = Recipe.query.all()
    
    class PDF(FPDF):
        def header(self):
            self.set_font('Arial', 'B', 16)
            self.cell(0, 10, 'Flavor Fusion - System Report', 0, 1, 'C')
            self.set_font('Arial', 'I', 10)
            self.cell(0, 10, f'Generated on: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', 0, 1, 'C')
            self.ln(10)
            
        def footer(self):
            self.set_y(-15)
            self.set_font('Arial', 'I', 8)
            self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    pdf = PDF()
    pdf.add_page()
    
    # System Statistics Section
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "System Statistics", 0, 1)
    pdf.set_font("Arial", size=12)
    
    stats = [
        f"Total Users: {counts['total_users']}",
        f"Total Recipes: {counts['total_recipes']}",
        f"Active Meal Plans: {counts['total_meal_plans']}",
        f"Pantry Items Tracked: {counts['total_pantry_items']}"
    ]
    
    for stat in stats:
        pdf.cell(10)
        pdf.cell(0, 10, stat, 0, 1)
    pdf.ln(10)
    
    # Users Section
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Registered Users", 0, 1)
    pdf.set_font("Arial", 'B', 12)
    
    # Table Header
    pdf.cell(20, 10, 'ID', 1)
    pdf.cell(60, 10, 'Username', 1)
    pdf.cell(80, 10, 'Email', 1)
    pdf.cell(30, 10, 'Role', 1)
    pdf.ln()
    
    # Table Rows
    pdf.set_font("Arial", size=10)
    for user in users:
        pdf.cell(20, 10, str(user.user_id), 1)
        pdf.cell(60, 10, user.username, 1)
        pdf.cell(80, 10, user.email, 1)
        pdf.cell(30, 10, user.role, 1)
        pdf.ln()
    pdf.ln(10)
    
    # Recipes Section (Summary)
    pdf.add_page()
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Recipe Catalog Summary", 0, 1)
    pdf.set_font("Arial", size=10)
    
    for recipe in recipes:
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, f"{recipe.name} (ID: {recipe.recipe_id})", 0, 1)
        pdf.set_font("Arial", size=10)
        pdf.cell(10)
        pdf.multi_cell(0, 8, f"Description: {recipe.description[:200]}..." if recipe.description else "No description")
        pdf.ln(2)

    response = make_response(pdf.output(dest='S').encode('latin-1'))
    response.headers['Content-Disposition'] = 'attachment; filename=system_report.pdf'
    response.mimetype = 'application/pdf'
    return response
