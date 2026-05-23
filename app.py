import os
from datetime import datetime
from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, flash, request, abort, send_from_directory
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.utils import secure_filename
from config import Config
from models import db, User, Jobseeker, Company, Job, Application
from forms import (
    LoginForm, JobseekerRegisterForm, CompanyRegisterForm,
    JobseekerProfileForm, CompanyProfileForm, JobForm,
    ApplicationForm, ApplicationFeedbackForm, SearchForm
)
from dotenv import load_dotenv
load_dotenv()  # 这一行必不可少！
load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = '请先登录以访问此页面'
login_manager.login_message_category = 'warning'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def save_file(file, subfolder=''):
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S%f')
        ext = filename.rsplit('.', 1)[1].lower()
        new_filename = f'{timestamp}.{ext}'
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], subfolder)
        os.makedirs(save_path, exist_ok=True)
        file_path = os.path.join(save_path, new_filename)
        file.save(file_path)
        return new_filename, filename
    return None, None


@app.context_processor
def inject_forms():
    return {'search_form': SearchForm()}


@app.route('/')
def index():
    hot_jobs = Job.query.filter_by(status='开放').order_by(Job.views.desc()).limit(6).all()
    new_jobs = Job.query.filter_by(status='开放').order_by(Job.created_at.desc()).limit(6).all()
    hot_companies = Company.query.filter(Company.jobs.any(Job.status == '开放')).limit(8).all()
    return render_template('index.html', hot_jobs=hot_jobs, new_jobs=new_jobs, hot_companies=hot_companies)


@app.route('/register/jobseeker', methods=['GET', 'POST'])
def register_jobseeker():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = JobseekerRegisterForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('该邮箱已被注册', 'danger')
            return redirect(url_for('register_jobseeker'))
        user = User(user_type='jobseeker', email=form.email.data)
        user.set_password(form.password.data)
        jobseeker = Jobseeker(name=form.name.data)
        user.jobseeker = jobseeker
        db.session.add(user)
        db.session.commit()
        flash('注册成功！请登录', 'success')
        return redirect(url_for('login'))
    return render_template('register_jobseeker.html', form=form)


@app.route('/register/company', methods=['GET', 'POST'])
def register_company():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = CompanyRegisterForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('该邮箱已被注册', 'danger')
            return redirect(url_for('register_company'))
        user = User(user_type='company', email=form.email.data)
        user.set_password(form.password.data)
        company = Company(name=form.name.data)
        user.company = company
        db.session.add(user)
        db.session.commit()
        flash('注册成功！请登录', 'success')
        return redirect(url_for('login'))
    return render_template('register_company.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('邮箱或密码错误', 'danger')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        flash('登录成功！', 'success')
        next_page = request.args.get('next')
        if not next_page:
            if user.is_jobseeker():
                next_page = url_for('jobseeker_dashboard')
            else:
                next_page = url_for('company_dashboard')
        return redirect(next_page)
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('已退出登录', 'info')
    return redirect(url_for('index'))


@app.route('/jobs')
def job_list():
    form = SearchForm(request.args, meta={'csrf': False})
    query = Job.query.filter_by(status='开放')
    if form.keyword.data:
        keyword = f'%{form.keyword.data}%'
        query = query.filter(
            (Job.title.like(keyword)) |
            (Job.description.like(keyword)) |
            (Job.requirements.like(keyword))
        )
    if form.city.data:
        query = query.filter(Job.city.like(f'%{form.city.data}%'))
    jobs = query.order_by(Job.created_at.desc()).paginate(page=request.args.get('page', 1, type=int), per_page=10)
    return render_template('job_list.html', jobs=jobs, form=form)


@app.route('/job/<int:job_id>')
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    job.views += 1
    db.session.commit()
    has_applied = False
    if current_user.is_authenticated and current_user.is_jobseeker():
        has_applied = Application.query.filter_by(
            jobseeker_id=current_user.jobseeker.id,
            job_id=job.id
        ).first() is not None
    return render_template('job_detail.html', job=job, has_applied=has_applied)


@app.route('/companies')
def company_list():
    form = SearchForm(request.args, meta={'csrf': False})
    query = Company.query
    if form.keyword.data:
        keyword = f'%{form.keyword.data}%'
        query = query.filter(
            (Company.name.like(keyword)) |
            (Company.description.like(keyword)) |
            (Company.industry.like(keyword))
        )
    if form.city.data:
        query = query.filter(Company.city.like(f'%{form.city.data}%'))
    companies = query.order_by(Company.created_at.desc()).paginate(page=request.args.get('page', 1, type=int), per_page=9)
    return render_template('company_list.html', companies=companies, form=form)


@app.route('/company/<int:company_id>')
def company_detail(company_id):
    company = Company.query.get_or_404(company_id)
    jobs = Job.query.filter_by(company_id=company.id, status='开放').order_by(Job.created_at.desc()).all()
    return render_template('company_detail.html', company=company, jobs=jobs)


@app.route('/jobseeker/profile', methods=['GET', 'POST'])
@login_required
def jobseeker_profile():
    if not current_user.is_jobseeker():
        abort(403)
    form = JobseekerProfileForm(obj=current_user.jobseeker)
    if form.validate_on_submit():
        form.populate_obj(current_user.jobseeker)
        if form.resume.data:
            saved_file, original_name = save_file(form.resume.data, 'resumes')
            if saved_file:
                current_user.jobseeker.resume_file = saved_file
                current_user.jobseeker.resume_name = original_name
        db.session.commit()
        flash('个人资料已更新', 'success')
        return redirect(url_for('jobseeker_profile'))
    return render_template('jobseeker_profile.html', form=form)


@app.route('/jobseeker/dashboard')
@login_required
def jobseeker_dashboard():
    if not current_user.is_jobseeker():
        abort(403)
    applications = Application.query.filter_by(
        jobseeker_id=current_user.jobseeker.id
    ).order_by(Application.applied_at.desc()).all()
    stats = {
        'total': len(applications),
        'pending': len([a for a in applications if a.status == '待审阅']),
        'reviewed': len([a for a in applications if a.status == '已查看']),
        'interview': len([a for a in applications if a.status == '面试邀请']),
        'hired': len([a for a in applications if a.status == '录用']),
        'rejected': len([a for a in applications if a.status == '不合适'])
    }
    return render_template('jobseeker_dashboard.html', applications=applications, stats=stats)


@app.route('/job/<int:job_id>/apply', methods=['GET', 'POST'])
@login_required
def apply_job(job_id):
    if not current_user.is_jobseeker():
        abort(403)
    job = Job.query.get_or_404(job_id)
    if job.status != '开放':
        flash('该职位已关闭', 'warning')
        return redirect(url_for('job_detail', job_id=job_id))
    existing = Application.query.filter_by(
        jobseeker_id=current_user.jobseeker.id,
        job_id=job_id
    ).first()
    if existing:
        flash('您已申请过该职位', 'warning')
        return redirect(url_for('job_detail', job_id=job_id))
    form = ApplicationForm()
    if form.validate_on_submit():
        application = Application(
            jobseeker_id=current_user.jobseeker.id,
            job_id=job_id,
            cover_letter=form.cover_letter.data
        )
        if form.resume.data:
            saved_file, original_name = save_file(form.resume.data, 'resumes')
            if saved_file:
                application.resume_file = saved_file
                application.resume_name = original_name
        else:
            application.resume_file = current_user.jobseeker.resume_file
            application.resume_name = current_user.jobseeker.resume_name
        db.session.add(application)
        db.session.commit()
        flash('申请已提交成功！', 'success')
        return redirect(url_for('jobseeker_dashboard'))
    return render_template('apply_job.html', form=form, job=job)


@app.route('/company/profile', methods=['GET', 'POST'])
@login_required
def company_profile():
    if not current_user.is_company():
        abort(403)
    form = CompanyProfileForm(obj=current_user.company)
    if form.validate_on_submit():
        form.populate_obj(current_user.company)
        db.session.commit()
        flash('企业信息已更新', 'success')
        return redirect(url_for('company_profile'))
    return render_template('company_profile.html', form=form)


@app.route('/company/dashboard')
@login_required
def company_dashboard():
    if not current_user.is_company():
        abort(403)
    jobs = Job.query.filter_by(company_id=current_user.company.id).order_by(Job.created_at.desc()).all()
    all_applications = []
    for job in jobs:
        all_applications.extend(job.applications)
    all_applications.sort(key=lambda x: x.applied_at, reverse=True)
    stats = {
        'total_jobs': len(jobs),
        'open_jobs': len([j for j in jobs if j.status == '开放']),
        'total_applications': len(all_applications),
        'pending': len([a for a in all_applications if a.status == '待审阅'])
    }
    return render_template('company_dashboard.html', jobs=jobs, applications=all_applications, stats=stats)


@app.route('/company/job/new', methods=['GET', 'POST'])
@login_required
def create_job():
    if not current_user.is_company():
        abort(403)
    form = JobForm()
    if form.validate_on_submit():
        job = Job(company_id=current_user.company.id)
        form.populate_obj(job)
        db.session.add(job)
        db.session.commit()
        flash('职位发布成功！', 'success')
        return redirect(url_for('company_dashboard'))
    return render_template('job_form.html', form=form, title='发布新职位')


@app.route('/company/job/<int:job_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_job(job_id):
    if not current_user.is_company():
        abort(403)
    job = Job.query.get_or_404(job_id)
    if job.company_id != current_user.company.id:
        abort(403)
    form = JobForm(obj=job)
    if form.validate_on_submit():
        form.populate_obj(job)
        db.session.commit()
        flash('职位更新成功！', 'success')
        return redirect(url_for('company_dashboard'))
    return render_template('job_form.html', form=form, title='编辑职位', job=job)


@app.route('/company/job/<int:job_id>/delete', methods=['POST'])
@login_required
def delete_job(job_id):
    if not current_user.is_company():
        abort(403)
    job = Job.query.get_or_404(job_id)
    if job.company_id != current_user.company.id:
        abort(403)
    db.session.delete(job)
    db.session.commit()
    flash('职位已删除', 'info')
    return redirect(url_for('company_dashboard'))


@app.route('/company/job/<int:job_id>/toggle', methods=['POST'])
@login_required
def toggle_job_status(job_id):
    if not current_user.is_company():
        abort(403)
    job = Job.query.get_or_404(job_id)
    if job.company_id != current_user.company.id:
        abort(403)
    job.status = '关闭' if job.status == '开放' else '开放'
    db.session.commit()
    flash(f'职位已{job.status}', 'info')
    return redirect(url_for('company_dashboard'))


@app.route('/company/application/<int:application_id>', methods=['GET', 'POST'])
@login_required
def review_application(application_id):
    if not current_user.is_company():
        abort(403)
    application = Application.query.get_or_404(application_id)
    if application.job.company_id != current_user.company.id:
        abort(403)
    form = ApplicationFeedbackForm(obj=application)
    if form.validate_on_submit():
        form.populate_obj(application)
        application.reviewed_at = datetime.utcnow()
        db.session.commit()
        flash('反馈已保存', 'success')
        return redirect(url_for('company_dashboard'))
    if application.status == '待审阅':
        application.status = '已查看'
        application.reviewed_at = datetime.utcnow()
        db.session.commit()
    return render_template('review_application.html', form=form, application=application)


@app.route('/uploads/resumes/<filename>')
@login_required
def download_resume(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)


@app.errorhandler(403)
def forbidden(error):
    return render_template('errors/403.html'), 403


@app.errorhandler(404)
def not_found(error):
    return render_template('errors/404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
