from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Project

main_bp = Blueprint('main', __name__)

@main_bp.route('/dashboard')
@login_required
def dashboard():
    projects = Project.query.filter_by(user_id=current_user.id).order_by(Project.created_at.desc()).all()
    return render_template('main/dashboard.html', projects=projects)
