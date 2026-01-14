from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from models import User
from database import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/', methods=['GET', 'POST'])
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username_or_mobile = request.form.get('username_or_mobile')
        password = request.form.get('password')
        
        if not username_or_mobile or not password:
            flash('⚠️ Please fill all fields', 'error')
            return render_template('auth/login.html')
        
        # Try to find user by username or mobile
        user = User.query.filter(
            (User.username == username_or_mobile) | (User.mobile == username_or_mobile)
        ).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash('✅ Login successful', 'success')
            return redirect(url_for('main.dashboard'))
        else:
            flash('❌ Wrong username/mobile or password', 'error')
            return render_template('auth/login.html')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('✅ Logged out successfully', 'success')
    return redirect(url_for('auth.login'))
