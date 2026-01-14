from database import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    mobile = db.Column(db.String(15), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    projects = db.relationship('Project', backref='owner', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    client_name = db.Column(db.String(200), nullable=False)
    budget = db.Column(db.Float, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), default='Ongoing')  # Ongoing, Completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    materials = db.relationship('Material', backref='project', lazy=True, cascade='all, delete-orphan')
    labors = db.relationship('Labor', backref='project', lazy=True, cascade='all, delete-orphan')
    expenses = db.relationship('Expense', backref='project', lazy=True, cascade='all, delete-orphan')
    
    def get_total_material_cost(self):
        return sum(m.total_cost for m in self.materials)
    
    def get_total_labor_cost(self):
        return sum(l.total_cost for l in self.labors)
    
    def get_total_expense(self):
        return sum(e.amount for e in self.expenses)
    
    def get_total_spent(self):
        return self.get_total_material_cost() + self.get_total_labor_cost() + self.get_total_expense()
    
    def get_remaining_budget(self):
        return self.budget - self.get_total_spent()
    
    def get_profit_loss(self):
        return self.get_remaining_budget()
    
    def is_profit(self):
        return self.get_profit_loss() >= 0
    
    def get_budget_used_percentage(self):
        if self.budget == 0:
            return 0
        return min((self.get_total_spent() / self.budget) * 100, 100)

class Material(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=False)
    material_type = db.Column(db.String(100), nullable=False)  # Cement, Steel, Sand, Bricks, Other
    quantity = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(50), default='bags')  # bags, kg, ton, cubic feet, pieces
    price_per_unit = db.Column(db.Float, nullable=False)
    total_cost = db.Column(db.Float, nullable=False)
    notes = db.Column(db.String(500))
    date_added = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __init__(self, **kwargs):
        super(Material, self).__init__(**kwargs)
        if self.quantity and self.price_per_unit:
            self.total_cost = self.quantity * self.price_per_unit

class Labor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=False)
    labor_type = db.Column(db.String(100), nullable=False)  # Mason, Helper, Carpenter, Electrician, Plumber
    daily_wage = db.Column(db.Float, nullable=False)
    number_of_days = db.Column(db.Integer, nullable=False)
    total_cost = db.Column(db.Float, nullable=False)
    notes = db.Column(db.String(500))
    date_added = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __init__(self, **kwargs):
        super(Labor, self).__init__(**kwargs)
        if self.daily_wage and self.number_of_days:
            self.total_cost = self.daily_wage * self.number_of_days

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=False)
    expense_type = db.Column(db.String(100), nullable=False)  # Transport, Repair, Food, Other
    amount = db.Column(db.Float, nullable=False)
    notes = db.Column(db.String(500))
    date_added = db.Column(db.DateTime, default=datetime.utcnow)
