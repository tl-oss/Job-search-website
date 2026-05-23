from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    user_type = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    jobseeker = db.relationship('Jobseeker', backref='user', uselist=False, cascade='all, delete-orphan')
    company = db.relationship('Company', backref='user', uselist=False, cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_jobseeker(self):
        return self.user_type == 'jobseeker'
    
    def is_company(self):
        return self.user_type == 'company'


class Jobseeker(db.Model):
    __tablename__ = 'jobseekers'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(10))
    age = db.Column(db.Integer)
    phone = db.Column(db.String(20))
    education = db.Column(db.String(50))
    major = db.Column(db.String(100))
    experience = db.Column(db.String(20))
    expected_salary = db.Column(db.String(50))
    expected_position = db.Column(db.String(100))
    city = db.Column(db.String(50))
    skills = db.Column(db.Text)
    self_intro = db.Column(db.Text)
    avatar = db.Column(db.String(255))
    resume_file = db.Column(db.String(255))
    resume_name = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    applications = db.relationship('Application', backref='jobseeker', cascade='all, delete-orphan')


class Company(db.Model):
    __tablename__ = 'companies'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    industry = db.Column(db.String(50))
    company_type = db.Column(db.String(50))
    size = db.Column(db.String(50))
    city = db.Column(db.String(50))
    address = db.Column(db.String(255))
    phone = db.Column(db.String(20))
    website = db.Column(db.String(255))
    description = db.Column(db.Text)
    logo = db.Column(db.String(255))
    verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    jobs = db.relationship('Job', backref='company', cascade='all, delete-orphan')


class Job(db.Model):
    __tablename__ = 'jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    salary_min = db.Column(db.Integer)
    salary_max = db.Column(db.Integer)
    salary_type = db.Column(db.String(20), default='月薪')
    city = db.Column(db.String(50))
    district = db.Column(db.String(50))
    experience = db.Column(db.String(50))
    education = db.Column(db.String(50))
    job_type = db.Column(db.String(20), default='全职')
    publish_type = db.Column(db.String(20), default='线上')
    department = db.Column(db.String(100))
    description = db.Column(db.Text)
    requirements = db.Column(db.Text)
    benefits = db.Column(db.Text)
    address = db.Column(db.String(255))
    contact_name = db.Column(db.String(50))
    contact_phone = db.Column(db.String(20))
    contact_email = db.Column(db.String(120))
    status = db.Column(db.String(20), default='开放')
    views = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    applications = db.relationship('Application', backref='job', cascade='all, delete-orphan')
    
    def get_salary_display(self):
        if self.salary_min and self.salary_max:
            return f'{self.salary_min}-{self.salary_max}K/{self.salary_type}'
        elif self.salary_min:
            return f'{self.salary_min}K以上/{self.salary_type}'
        else:
            return '面议'


class Application(db.Model):
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    jobseeker_id = db.Column(db.Integer, db.ForeignKey('jobseekers.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    resume_file = db.Column(db.String(255))
    resume_name = db.Column(db.String(255))
    cover_letter = db.Column(db.Text)
    status = db.Column(db.String(20), default='待审阅')
    feedback = db.Column(db.Text)
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    reviewed_at = db.Column(db.DateTime)
    
    __table_args__ = (
        db.UniqueConstraint('jobseeker_id', 'job_id', name='unique_application'),
    )
