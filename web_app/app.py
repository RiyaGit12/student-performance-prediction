"""
Flask Web Application for Student Performance Prediction
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import joblib
import numpy as np
import os
from pathlib import Path
import sqlite3
import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = 'student_performance_secret_key_2026'  # For session management

# Get the directory of this file
BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
MODEL_DIR = PROJECT_ROOT / 'ml_model'

# SQLite DB path
DB_PATH = BASE_DIR / 'database.db'

# Demo credentials (educator and student)
DEMO_USERS = {
    'educator1': {'password': 'pass123', 'role': 'educator'},
    'student1': {'password': 'pass123', 'role': 'student'}
}

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Load the trained model and encoders
try:
    model = joblib.load(MODEL_DIR / 'student_performance_model.pkl')
    label_encoders = joblib.load(MODEL_DIR / 'label_encoders.pkl')
    print("Model and encoders loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    print("Please train the model first by running train_model.py")
    model = None
    label_encoders = None

# Feature order (must match the order used during training)
FEATURE_ORDER = ['gender', 'race_ethnicity', 'parental_level_of_education', 'lunch', 'test_preparation_course']

# Category options for dropdown menus
CATEGORY_OPTIONS = {
    'gender': ['female', 'male'],
    'race_ethnicity': ['group A', 'group B', 'group C', 'group D', 'group E'],
    'parental_level_of_education': ['some high school', 'high school graduate', 'some college', 'associate\'s degree', 'bachelor\'s degree', 'master\'s degree'],
    'lunch': ['free/reduced', 'standard'],
    'test_preparation_course': ['none', 'completed']
}

def prepare_features(data):
    """Prepare features for prediction."""
    features = []
    
    for feature in FEATURE_ORDER:
        if feature in label_encoders:
            # Encode categorical variable
            encoded_value = label_encoders[feature].transform([data[feature]])[0]
            features.append(encoded_value)
        else:
            features.append(data[feature])
    
    return np.array(features).reshape(1, -1)


def get_db_connection():
    """Return a sqlite3 connection."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def save_prediction_to_db(gender, math_score, reading_score, writing_score, prediction_result):
    """Insert a prediction record into the database."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO student_predictions (gender, math_score, reading_score, writing_score, prediction_result, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                gender,
                math_score,
                reading_score,
                writing_score,
                prediction_result,
                datetime.datetime.utcnow().isoformat(),
            ),
        )
        conn.commit()
    except Exception as e:
        print(f"Failed to save prediction to DB: {e}")
    finally:
        try:
            conn.close()
        except Exception:
            pass

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handle login page and authentication."""
    if request.method == 'GET':
        # Show login page if not logged in
        if 'user' in session:
            return redirect(url_for('index'))
        return render_template('login.html')
    
    # Handle POST request
    data = request.get_json() if request.is_json else request.form
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    role = data.get('role', 'educator')
    
    # Validate credentials
    if username in DEMO_USERS and DEMO_USERS[username]['password'] == password:
        session['user'] = username
        session['role'] = role
        
        if request.is_json:
            return jsonify({'success': True, 'message': 'Login successful'})
        return redirect(url_for('index'))
    
    error_msg = 'Invalid username or password'
    if request.is_json:
        return jsonify({'success': False, 'error': error_msg}), 401
    return render_template('login.html', error=error_msg), 401


@app.route('/logout')
def logout():
    """Logout user."""
    session.clear()
    return redirect(url_for('login'))


@app.route('/')
@login_required
def index():
    """Render the main page."""
    # Load history records from the database to show on the main page
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM student_predictions ORDER BY id DESC')
        rows = cur.fetchall()
        conn.close()
    except Exception as e:
        print(f"Error loading history: {e}")
        rows = []

    user = session.get('user', 'User')
    role = session.get('role', 'educator')
    return render_template('index.html', categories=CATEGORY_OPTIONS, records=rows, user=user, role=role)

@app.route('/predict', methods=['POST'])
@login_required
def predict():
    """Handle prediction requests."""
    if model is None:
        return jsonify({
            'error': 'Model not loaded. Please train the model first.',
            'success': False
        }), 500
    
    try:
        # Get data from request
        data = request.get_json()
        
        # Validate input
        for field in FEATURE_ORDER:
            if field not in data:
                return jsonify({
                    'error': f'Missing field: {field}',
                    'success': False
                }), 400
        
        # Prepare features
        features = prepare_features(data)
        
        # Make prediction
        prediction = model.predict(features)[0]
        
        # Round to 2 decimal places
        prediction = round(prediction, 2)
        
        # Ensure prediction is within valid range (0-100)
        prediction = max(0, min(100, prediction))
        
        # Save prediction to DB (math/reading/writing unknown here -> set to NULL)
        try:
            save_prediction_to_db(
                data.get('gender'),
                None,
                None,
                None,
                float(prediction),
            )
        except Exception as e:
            print(f"Warning: failed to save prediction: {e}")

        return jsonify({
            'prediction': prediction,
            'success': True
        })
    
    except Exception as e:
        return jsonify({
            'error': f'Prediction error: {str(e)}',
            'success': False
        }), 400

@app.route('/batch_predict', methods=['POST'])
@login_required
def batch_predict():
    """Handle batch prediction requests."""
    if model is None:
        return jsonify({
            'error': 'Model not loaded. Please train the model first.',
            'success': False
        }), 500
    
    try:
        data = request.get_json()
        students = data.get('students', [])
        
        if not students:
            return jsonify({
                'error': 'No student data provided',
                'success': False
            }), 400
        
        predictions = []
        for student in students:
            try:
                features = prepare_features(student)
                pred = model.predict(features)[0]
                pred = round(max(0, min(100, pred)), 2)

                # Save each batch prediction (scores unknown -> NULL)
                try:
                    save_prediction_to_db(
                        student.get('gender'),
                        None,
                        None,
                        None,
                        float(pred),
                    )
                except Exception as e:
                    print(f"Warning: failed to save batch prediction: {e}")

                predictions.append({
                    'name': student.get('name', 'N/A'),
                    'prediction': pred,
                    'success': True
                })
            except Exception as e:
                predictions.append({
                    'name': student.get('name', 'N/A'),
                    'error': str(e),
                    'success': False
                })
        
        return jsonify({
            'predictions': predictions,
            'success': True
        })
    
    except Exception as e:
        return jsonify({
            'error': f'Batch prediction error: {str(e)}',
            'success': False
        }), 400

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    model_loaded = model is not None
    return jsonify({
        'status': 'healthy' if model_loaded else 'model_not_loaded',
        'model_loaded': model_loaded
    })


# Note: history view merged into the main page; standalone /history route removed.

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Not found', 'success': False}), 404

@app.before_request
def check_login():
    """Redirect to login if user is not authenticated (except for login and health endpoints)."""
    allowed_routes = ['login', 'health', 'static']
    if request.endpoint and request.endpoint not in allowed_routes and 'user' not in session:
        return redirect(url_for('login'))

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error', 'success': False}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
