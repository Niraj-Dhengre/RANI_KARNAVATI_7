from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json

db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    branch = db.Column(db.String(100))
    year = db.Column(db.String(20))
    cgpa = db.Column(db.Float)
    backlogs = db.Column(db.Integer, default=0)
    skills = db.Column(db.Text)  # JSON array as string
    resume = db.Column(db.String(255))
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    company_name = db.Column(db.String(200), nullable=False)
    contact_person = db.Column(db.String(100))
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Drive(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    job_title = db.Column(db.String(200), nullable=False)
    job_description = db.Column(db.Text)
    ctc = db.Column(db.String(50))
    location = db.Column(db.String(200))
    status = db.Column(db.String(20), default='Active')
    
    # Eligibility criteria
    min_cgpa = db.Column(db.Float)
    max_backlogs = db.Column(db.Integer, default=0)
    eligible_branches = db.Column(db.Text)  # JSON array
    eligible_years = db.Column(db.Text)  # JSON array
    required_skills = db.Column(db.Text)  # JSON array
    
    company = db.relationship('Company', backref='drives')

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey('drive.id'), nullable=False)
    status = db.Column(db.String(50), default='Applied')
    eligibility_check = db.Column(db.Text)  # JSON with explanation
    rejection_reason = db.Column(db.Text)
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    student = db.relationship('Student', backref='applications')
    drive = db.relationship('Drive', backref='applications')