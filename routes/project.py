from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required, current_user
from models import Project, Material, Labor, Expense
from database import db
from datetime import datetime
from io import BytesIO
from xhtml2pdf import pisa
from flask import render_template_string

project_bp = Blueprint('project', __name__, url_prefix='/project')

@project_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_project():
    if request.method == 'POST':
        name = request.form.get('name')
        client_name = request.form.get('client_name')
        budget = request.form.get('budget')
        start_date = request.form.get('start_date')
        status = request.form.get('status', 'Ongoing')
        
        # Validation
        if not all([name, client_name, budget, start_date]):
            flash('⚠️ Please fill all fields', 'error')
            return render_template('project/add_project.html')
        
        try:
            budget = float(budget)
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        except ValueError:
            flash('❌ Invalid budget or date format', 'error')
            return render_template('project/add_project.html')
        
        project = Project(
            name=name,
            client_name=client_name,
            budget=budget,
            start_date=start_date,
            status=status,
            user_id=current_user.id
        )
        
        db.session.add(project)
        db.session.commit()
        
        flash('✅ Project added successfully', 'success')
        return redirect(url_for('main.dashboard'))
    
    return render_template('project/add_project.html')

@project_bp.route('/<int:project_id>')
@login_required
def view_project(project_id):
    project = Project.query.get_or_404(project_id)
    
    # Check if user owns this project
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    return render_template('project/view_project.html', project=project)

@project_bp.route('/<int:project_id>/add-material', methods=['POST'])
@login_required
def add_material(project_id):
    project = Project.query.get_or_404(project_id)
    
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    material_type = request.form.get('material_type')
    quantity = request.form.get('quantity')
    unit = request.form.get('unit', 'bags')
    price_per_unit = request.form.get('price_per_unit')
    notes = request.form.get('notes', '')
    
    if not all([material_type, quantity, price_per_unit]):
        flash('⚠️ Please fill all required fields', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    try:
        quantity = float(quantity)
        price_per_unit = float(price_per_unit)
    except ValueError:
        flash('❌ Invalid number format', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    material = Material(
        project_id=project_id,
        material_type=material_type,
        quantity=quantity,
        unit=unit,
        price_per_unit=price_per_unit,
        notes=notes
    )
    
    db.session.add(material)
    db.session.commit()
    
    flash(f'✅ Material added: ₹{material.total_cost:,.0f} cut from budget', 'success')
    return redirect(url_for('project.view_project', project_id=project_id))

@project_bp.route('/<int:project_id>/add-labor', methods=['POST'])
@login_required
def add_labor(project_id):
    project = Project.query.get_or_404(project_id)
    
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    labor_type = request.form.get('labor_type')
    daily_wage = request.form.get('daily_wage')
    number_of_days = request.form.get('number_of_days')
    notes = request.form.get('notes', '')
    
    if not all([labor_type, daily_wage, number_of_days]):
        flash('⚠️ Please fill all required fields', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    try:
        daily_wage = float(daily_wage)
        number_of_days = int(number_of_days)
    except ValueError:
        flash('❌ Invalid number format', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    labor = Labor(
        project_id=project_id,
        labor_type=labor_type,
        daily_wage=daily_wage,
        number_of_days=number_of_days,
        notes=notes
    )
    
    db.session.add(labor)
    db.session.commit()
    
    flash(f'✅ Labor cost added: ₹{labor.total_cost:,.0f}', 'success')
    return redirect(url_for('project.view_project', project_id=project_id))

@project_bp.route('/<int:project_id>/add-expense', methods=['POST'])
@login_required
def add_expense(project_id):
    project = Project.query.get_or_404(project_id)
    
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    expense_type = request.form.get('expense_type')
    amount = request.form.get('amount')
    notes = request.form.get('notes', '')
    
    if not all([expense_type, amount]):
        flash('⚠️ Please fill amount', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    try:
        amount = float(amount)
    except ValueError:
        flash('❌ Invalid amount', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    expense = Expense(
        project_id=project_id,
        expense_type=expense_type,
        amount=amount,
        notes=notes
    )
    
    db.session.add(expense)
    db.session.commit()
    
    flash(f'✅ Expense added: ₹{expense.amount:,.0f}', 'success')
    return redirect(url_for('project.view_project', project_id=project_id))

@project_bp.route('/<int:project_id>/download-report')
@login_required
def download_report(project_id):
    project = Project.query.get_or_404(project_id)
    
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    # Render PDF template
    html_content = render_template('project/report_pdf.html', project=project, user=current_user)
    
    # Generate PDF using xhtml2pdf
    pdf_buffer = BytesIO()
    pisa_status = pisa.CreatePDF(html_content, dest=pdf_buffer)
    
    if pisa_status.err:
        flash('❌ Error generating PDF', 'error')
        return redirect(url_for('project.view_project', project_id=project_id))
    
    pdf_buffer.seek(0)
    
    # Create filename
    filename = f"{project.name.replace(' ', '_')}_Report.pdf"
    
    # Send PDF as download
    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=filename
    )

@project_bp.route('/<int:project_id>/delete', methods=['POST'])
@login_required
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)
    
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    db.session.delete(project)
    db.session.commit()
    
    flash('✅ Project deleted successfully', 'success')
    return redirect(url_for('main.dashboard'))

@project_bp.route('/<int:project_id>/update-status', methods=['POST'])
@login_required
def update_status(project_id):
    project = Project.query.get_or_404(project_id)
    
    if project.user_id != current_user.id:
        flash('❌ Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    new_status = request.form.get('status')
    if new_status in ['Ongoing', 'Completed']:
        project.status = new_status
        db.session.commit()
        flash(f'✅ Status updated to {new_status}', 'success')
    else:
        flash('❌ Invalid status', 'error')
    
    return redirect(url_for('project.view_project', project_id=project_id))
