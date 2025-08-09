from flask import render_template, request, redirect, url_for, session, flash
from app import app, db
from models import (Admin, PersonalInfo, ProfessionalSummary, SkillCategory, 
                   Skill, Experience, Award, Education, Language, Hobby)

def login_required(f):
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@app.route('/')
def index():
    personal_info = PersonalInfo.query.first()
    summary = ProfessionalSummary.query.first()
    skill_categories = SkillCategory.query.order_by(SkillCategory.order).all()
    experiences = Experience.query.order_by(Experience.order).all()
    awards = Award.query.order_by(Award.order).all()
    education = Education.query.first()
    languages = Language.query.order_by(Language.order).all()
    hobbies = Hobby.query.order_by(Hobby.order).all()
    
    return render_template('index.html',
                         personal_info=personal_info,
                         summary=summary,
                         skill_categories=skill_categories,
                         experiences=experiences,
                         awards=awards,
                         education=education,
                         languages=languages,
                         hobbies=hobbies)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        admin = Admin.query.filter_by(username=username).first()
        if admin and admin.check_password(password):
            session['admin_logged_in'] = True
            session['admin_username'] = username
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('admin/login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    session.pop('admin_username', None)
    return redirect(url_for('index'))

@app.route('/admin')
@login_required
def admin_dashboard():
    return render_template('admin/dashboard.html')

@app.route('/admin/summary', methods=['GET', 'POST'])
@login_required
def edit_summary():
    summary = ProfessionalSummary.query.first()
    
    if request.method == 'POST':
        content = request.form['content']
        
        if summary:
            summary.content = content
        else:
            summary = ProfessionalSummary(content=content)
            db.session.add(summary)
        
        db.session.commit()
        flash('Professional summary updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/edit_summary.html', summary=summary)

@app.route('/admin/skills')
@login_required
def manage_skills():
    categories = SkillCategory.query.order_by(SkillCategory.order).all()
    return render_template('admin/manage_skills.html', categories=categories)

@app.route('/admin/skills/category/add', methods=['POST'])
@login_required
def add_skill_category():
    name = request.form['name']
    order = request.form.get('order', 0)
    
    category = SkillCategory(name=name, order=int(order))
    db.session.add(category)
    db.session.commit()
    
    flash('Skill category added successfully!', 'success')
    return redirect(url_for('manage_skills'))

@app.route('/admin/skills/category/<int:category_id>/delete', methods=['POST'])
@login_required
def delete_skill_category(category_id):
    category = SkillCategory.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    
    flash('Skill category deleted successfully!', 'success')
    return redirect(url_for('manage_skills'))

@app.route('/admin/skills/add', methods=['POST'])
@login_required
def add_skill():
    name = request.form['name']
    category_id = request.form['category_id']
    order = request.form.get('order', 0)
    
    skill = Skill(name=name, category_id=int(category_id), order=int(order))
    db.session.add(skill)
    db.session.commit()
    
    flash('Skill added successfully!', 'success')
    return redirect(url_for('manage_skills'))

@app.route('/admin/skills/<int:skill_id>/delete', methods=['POST'])
@login_required
def delete_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    db.session.delete(skill)
    db.session.commit()
    
    flash('Skill deleted successfully!', 'success')
    return redirect(url_for('manage_skills'))

@app.route('/admin/experience')
@login_required
def manage_experience():
    experiences = Experience.query.order_by(Experience.order).all()
    return render_template('admin/manage_experience.html', experiences=experiences)

@app.route('/admin/experience/add', methods=['POST'])
@login_required
def add_experience():
    experience = Experience(
        company=request.form['company'],
        position=request.form['position'],
        start_date=request.form['start_date'],
        end_date=request.form['end_date'],
        client=request.form.get('client', ''),
        project=request.form.get('project', ''),
        description=request.form.get('description', ''),
        order=int(request.form.get('order', 0))
    )
    
    db.session.add(experience)
    db.session.commit()
    
    flash('Experience added successfully!', 'success')
    return redirect(url_for('manage_experience'))

@app.route('/admin/experience/<int:exp_id>/delete', methods=['POST'])
@login_required
def delete_experience(exp_id):
    experience = Experience.query.get_or_404(exp_id)
    db.session.delete(experience)
    db.session.commit()
    
    flash('Experience deleted successfully!', 'success')
    return redirect(url_for('manage_experience'))

@app.route('/admin/awards')
@login_required
def manage_awards():
    awards = Award.query.order_by(Award.order).all()
    return render_template('admin/manage_awards.html', awards=awards)

@app.route('/admin/awards/add', methods=['POST'])
@login_required
def add_award():
    award = Award(
        title=request.form['title'],
        description=request.form.get('description', ''),
        order=int(request.form.get('order', 0))
    )
    
    db.session.add(award)
    db.session.commit()
    
    flash('Award added successfully!', 'success')
    return redirect(url_for('manage_awards'))

@app.route('/admin/awards/<int:award_id>/delete', methods=['POST'])
@login_required
def delete_award(award_id):
    award = Award.query.get_or_404(award_id)
    db.session.delete(award)
    db.session.commit()
    
    flash('Award deleted successfully!', 'success')
    return redirect(url_for('manage_awards'))

@app.route('/admin/education', methods=['GET', 'POST'])
@login_required
def edit_education():
    education = Education.query.first()
    
    if request.method == 'POST':
        if education:
            education.degree = request.form['degree']
            education.institution = request.form['institution']
            education.year = request.form['year']
            education.location = request.form.get('location', '')
        else:
            education = Education(
                degree=request.form['degree'],
                institution=request.form['institution'],
                year=request.form['year'],
                location=request.form.get('location', '')
            )
            db.session.add(education)
        
        db.session.commit()
        flash('Education information updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/edit_education.html', education=education)

@app.route('/admin/personal', methods=['GET', 'POST'])
@login_required
def edit_personal():
    personal_info = PersonalInfo.query.first()
    
    if request.method == 'POST':
        if personal_info:
            personal_info.name = request.form['name']
            personal_info.email = request.form['email']
            personal_info.phone = request.form['phone']
            personal_info.github = request.form['github']
            personal_info.location = request.form['location']
        else:
            personal_info = PersonalInfo(
                name=request.form['name'],
                email=request.form['email'],
                phone=request.form['phone'],
                github=request.form['github'],
                location=request.form['location']
            )
            db.session.add(personal_info)
        
        db.session.commit()
        flash('Personal information updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/edit_personal.html', personal_info=personal_info)

@app.route('/admin/languages')
@login_required
def manage_languages():
    languages = Language.query.order_by(Language.order).all()
    return render_template('admin/manage_languages.html', languages=languages)

@app.route('/admin/languages/add', methods=['POST'])
@login_required
def add_language():
    name = request.form['name']
    order = request.form.get('order', 0)
    
    language = Language(name=name, order=int(order))
    db.session.add(language)
    db.session.commit()
    
    flash('Language added successfully!', 'success')
    return redirect(url_for('manage_languages'))

@app.route('/admin/languages/<int:lang_id>/delete', methods=['POST'])
@login_required
def delete_language(lang_id):
    language = Language.query.get_or_404(lang_id)
    db.session.delete(language)
    db.session.commit()
    
    flash('Language deleted successfully!', 'success')
    return redirect(url_for('manage_languages'))

@app.route('/admin/hobbies')
@login_required
def manage_hobbies():
    hobbies = Hobby.query.order_by(Hobby.order).all()
    return render_template('admin/manage_hobbies.html', hobbies=hobbies)

@app.route('/admin/hobbies/add', methods=['POST'])
@login_required
def add_hobby():
    name = request.form['name']
    order = request.form.get('order', 0)
    
    hobby = Hobby(name=name, order=int(order))
    db.session.add(hobby)
    db.session.commit()
    
    flash('Hobby added successfully!', 'success')
    return redirect(url_for('manage_hobbies'))

@app.route('/admin/hobbies/<int:hobby_id>/delete', methods=['POST'])
@login_required
def delete_hobby(hobby_id):
    hobby = Hobby.query.get_or_404(hobby_id)
    db.session.delete(hobby)
    db.session.commit()
    
    flash('Hobby deleted successfully!', 'success')
    return redirect(url_for('manage_hobbies'))
