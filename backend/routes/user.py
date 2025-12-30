from flask import Blueprint, render_template, session, redirect, url_for
from backend.models import User, MealPlan, Recipe
from backend.services.recommendation_engine import RecommendationEngine

user_bp = Blueprint('user', __name__, url_prefix='/dashboard')

@user_bp.route('/user')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user_id = session['user_id']
    user = User.query.get(user_id)
    
    # Get recent meal plans
    recent_plans = MealPlan.query.filter_by(user_id=user_id).order_by(MealPlan.created_at.desc()).limit(3).all()
    
    # Get recommendations
    rec_engine = RecommendationEngine()
    pantry_recommendations = rec_engine.get_recommendations(user_id)
    personalized_recommendations = rec_engine.get_personalized_recommendations(user_id)
    
    return render_template('dashboards/user_dashboard.html', 
                           user=user, 
                           recent_plans=recent_plans,
                           pantry_recommendations=pantry_recommendations,
                           personalized_recommendations=personalized_recommendations)
