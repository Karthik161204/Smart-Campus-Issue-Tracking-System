import os
from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')
DATABASE_DIR = os.path.join(BASE_DIR, 'database')
os.makedirs(DATABASE_DIR, exist_ok=True)
DB_PATH = os.path.join(DATABASE_DIR, 'smart_campus.db').replace('\\', '/')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
app.secret_key = 'smart-campus-secret'
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_PATH}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# â”€â”€â”€ MODELS â”€â”€â”€
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False) # admin, staff, user

class Issue(db.Model):
    id = db.Column(db.String(20), primary_key=True) # e.g. ISS-1234
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    priority = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), default='Reported')
    reported_by = db.Column(db.String(120), nullable=False) # email
    assigned_to = db.Column(db.String(100)) # Staff Name
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    image = db.Column(db.Text) # Base64 string
    after_image = db.Column(db.Text) # Base64 string

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.String(200), nullable=False)
    issue_id = db.Column(db.String(20), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# â”€â”€â”€ AUTH ENDPOINTS â”€â”€â”€
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(email=data.get('email')).first()
    
    if user and check_password_hash(user.password, data.get('password')):
        if user.role != data.get('role'):
             return jsonify({'error': 'Incorrect role selected'}), 401
        
        session['user_id'] = user.id
        session['user_name'] = user.name
        session['user_email'] = user.email
        session['user_role'] = user.role
        
        return jsonify({
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'role': user.role
        })
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logged out'})

@app.route('/api/auth/me', methods=['GET'])
def get_me():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    return jsonify({
        'name': session['user_name'],
        'email': session['user_email'],
        'role': session['user_role']
    })

# â”€â”€â”€ ISSUE ENDPOINTS â”€â”€â”€
@app.route('/api/issues', methods=['GET'])
def get_issues():
    issues = Issue.query.order_by(Issue.created_at.desc()).all()
    return jsonify([{
        'id': i.id,
        'title': i.title,
        'description': i.description,
        'category': i.category,
        'location': i.location,
        'priority': i.priority,
        'status': i.status,
        'reportedBy': i.reported_by,
        'assignedTo': i.assigned_to,
        'createdAt': i.created_at.isoformat(),
        'image': i.image,
        'afterImage': i.after_image
    } for i in issues])

@app.route('/api/issues', methods=['POST'])
def create_issue():
    data = request.json
    new_issue = Issue(
        id=data.get('id'),
        title=data.get('title'),
        description=data.get('description'),
        category=data.get('category'),
        location=data.get('location'),
        priority=data.get('priority'),
        reported_by=data.get('reportedBy'),
        image=data.get('image')
