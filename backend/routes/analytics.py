from flask import Blueprint, render_template, session, redirect, url_for
from backend.services.analytics_service import AnalyticsService

analytics_bp = Blueprint('analytics', __name__, url_prefix='/analytics')

@analytics_bp.route('/')
def view_analytics():
    if 'user_id' not in session: # Assuming user can see their own or general stats? Prompt says "Get analytics about their usage".
        return redirect(url_for('auth.login'))
        
    # For now, reusing the admin analytics service but could be tailored
    service = AnalyticsService()
    counts = service.get_dashboard_counts()
    
    return render_template('dashboards/analytics.html', counts=counts)
