from flask import Flask
from flask_login import LoginManager
from database import db
import os

login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///construction.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = '⚠️ Please login first'
    
    # Add Python built-in functions to Jinja2
    app.jinja_env.globals.update(abs=abs, min=min, max=max, round=round)
    
    # Must be outside app context for blueprints
    from models import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints
    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.project import project_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(project_bp)
    
    # Create database tables within app context
    with app.app_context():
        db.create_all()
        
        # Create default user if none exists
        try:
            existing_users = db.session.query(User).count()
            if existing_users == 0:
                default_user = User(
                    username='admin',
                    mobile='9876543210',
                    name='Admin User'
                )
                default_user.set_password('admin123')
                db.session.add(default_user)
                db.session.commit()
                print("✅ Default user created: username='admin', password='admin123'")
        except Exception as e:
            print(f"Note: {e}")
    
    return app

# Create app instance for gunicorn
app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
