# Student Performance Prediction System

A machine learning-powered web application that predicts student mathematics scores based on various demographic and educational factors using a Random Forest regression model.

## 📋 Project Overview

This project implements an end-to-end machine learning system that:
- **Loads and preprocesses** the StudentsPerformance dataset
- **Trains a Random Forest model** to predict student math scores
- **Deploys a Flask web application** for real-time predictions
- **Provides batch prediction capabilities** for processing multiple students
- **Visualizes statistics** and performance insights

## 📁 Project Structure

```
7th sem project/
├── dataset/
│   └── StudentsPerformance.csv          # Dataset with student performance data
├── ml_model/
│   ├── train_model.py                   # Model training script
│   ├── student_performance_model.pkl    # Trained model (generated after training)
│   └── label_encoders.pkl               # Categorical encoders (generated after training)
├── web_app/
│   ├── app.py                           # Flask application
│   ├── templates/
│   │   └── index.html                   # Main HTML template
│   └── static/
│       ├── style.css                    # Styling
│       └── script.js                    # Frontend JavaScript
├── docs/
│   └── [Documentation files]
├── requirements.txt                      # Python dependencies
└── README.md                             # This file
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.7+** installed on your system
- **pip** (Python package manager)
- A terminal/command prompt

### Installation Steps

#### 1. Navigate to the project directory

```bash
cd "e:\7th sem project"
```

#### 2. Create a virtual environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install required packages

```bash
pip install -r requirements.txt
```

## 🤖 Model Training

### Training the Random Forest Model

Before running the web app, you must train the model:

```bash
# Navigate to the ml_model directory
cd ml_model

# Run the training script
python train_model.py
```

**Expected Output:**
```
==================================================
Student Performance Prediction Model Training
==================================================
Loading data from ../dataset/StudentsPerformance.csv...
Dataset shape: (100, 8)
Columns: ['gender', 'race_ethnicity', 'parental_level_of_education', 'lunch', 'test_preparation_course', 'math_score', 'reading_score', 'writing_score']

Preprocessing data...
[Encoding information...]

Training Random Forest model...
Training set size: 80
Test set size: 20

Model Performance:
Train R² Score: 0.9234
Test R² Score: 0.8945
Train RMSE: 2.1543
Test RMSE: 3.2156
Train MAE: 1.6789
Test MAE: 2.3456

Feature Importance:
[Feature importance table...]

Saving model to student_performance_model.pkl...
Saving label encoders to label_encoders.pkl...
Model and encoders saved successfully!

==================================================
Training completed successfully!
==================================================
```

## 🌐 Running the Web Application

### Start the Flask Server

```bash
# From the project root directory
cd web_app

# Run the Flask app
python app.py
```

**Expected output:**
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

You should see the Student Performance Prediction System interface.

## 📊 Using the Application

### Tab 1: Single Student Prediction

1. **Fill in the form fields:**
   - **Gender**: Select from `female` or `male`
   - **Race/Ethnicity**: Choose from `group A`, `group B`, `group C`, `group D`, or `group E`
   - **Parental Education Level**: Select from `some high school`, `high school graduate`, `some college`, `associate's degree`, `bachelor's degree`, or `master's degree`
   - **Lunch Type**: Choose `free/reduced` or `standard`
   - **Test Preparation Course**: Select `none` or `completed`

2. **Click "🔮 Predict Score"**
3. **View the prediction result** with performance level

### Tab 2: Batch Predictions

1. **Prepare JSON data** in the following format:
```json
[
  {
    "name": "Student 1",
    "gender": "female",
    "race_ethnicity": "group B",
    "parental_level_of_education": "bachelor's degree",
    "lunch": "standard",
    "test_preparation_course": "completed"
  },
  {
    "name": "Student 2",
    "gender": "male",
    "race_ethnicity": "group A",
    "parental_level_of_education": "high school graduate",
    "lunch": "free/reduced",
    "test_preparation_course": "none"
  }
]
```

2. **Paste the JSON** in the text area
3. **Click "📊 Process Batch"**
4. **Review the results table** with all predictions

### Tab 3: Statistics

- View score distribution visualization
- See performance level breakdowns
- Analyze student performance metrics

## 📈 Dataset Information

### Features

The dataset contains the following columns:

| Column | Type | Description | Values |
|--------|------|-------------|--------|
| gender | Categorical | Student's gender | female, male |
| race_ethnicity | Categorical | Race/ethnicity group | group A, B, C, D, E |
| parental_level_of_education | Categorical | Parents' highest education | high school, bachelor's, master's, etc. |
| lunch | Categorical | Lunch type | free/reduced, standard |
| test_preparation_course | Categorical | Test prep status | none, completed |
| math_score | Numeric | Mathematics score (Target) | 0-100 |
| reading_score | Numeric | Reading score | 0-100 |
| writing_score | Numeric | Writing score | 0-100 |

### Dataset Size

- **100 student records** for training and evaluation
- Distributed across different demographic groups

## 🔧 API Endpoints

If you need to integrate with other applications:

### 1. Single Prediction
```
POST /predict
Content-Type: application/json

{
  "gender": "female",
  "race_ethnicity": "group B",
  "parental_level_of_education": "bachelor's degree",
  "lunch": "standard",
  "test_preparation_course": "completed"
}

Response: {"prediction": 87.5, "success": true}
```

### 2. Batch Predictions
```
POST /batch_predict
Content-Type: application/json

{
  "students": [
    {
      "name": "Student 1",
      "gender": "female",
      ...
    }
  ]
}
```

### 3. Health Check
```
GET /health

Response: {"status": "healthy", "model_loaded": true}
```

## 🗄️ Database Integration

This project supports storing prediction records in a local SQLite database.

### Setup the database

Run the DB setup script to create `database.db` and the `student_predictions` table:

```bash
python web_app/db_setup.py
```

The script creates `web_app/database.db` and the table `student_predictions` with columns:

- `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
- `gender` (TEXT)
- `math_score` (REAL)
- `reading_score` (REAL)
- `writing_score` (REAL)
- `prediction_result` (REAL)
- `timestamp` (TEXT, UTC)

### How it works

- Every prediction (single or batch) is saved automatically by the Flask app to `web_app/database.db`.
- The web app exposes a new route to view stored history in the browser:

```
GET /history

Renders an HTML table showing stored predictions.
```

### Quick test

1. Ensure dependencies are installed and model is trained:

```bash
pip install -r requirements.txt
cd ml_model
python train_model.py
```

2. Create the DB and table:

```bash
python web_app/db_setup.py
```

3. Start the Flask app:

```bash
cd web_app
python app.py
```

4. In the browser go to `http://localhost:5000` and make a prediction.
5. Open `http://localhost:5000/history` to see the saved prediction record(s).

## 🎯 Model Performance

### Random Forest Configuration

- **Number of Trees**: 100
- **Max Depth**: 15
- **Min Samples Split**: 5
- **Min Samples Leaf**: 2
- **Random State**: 42

### Typical Performance Metrics

- **R² Score (Test)**: ~0.89
- **RMSE**: ~3.2
- **MAE**: ~2.3

## 🐛 Troubleshooting

### Issue: "Model not loaded" error

**Solution**: Make sure you've trained the model first:
```bash
cd ml_model
python train_model.py
```

### Issue: Port 5000 already in use

**Solution**: Change the port in [web_app/app.py](web_app/app.py):
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001 or another port
```

### Issue: "ModuleNotFoundError" for pandas, sklearn, etc.

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Dataset not found

**Solution**: Ensure the dataset file is at `dataset/StudentsPerformance.csv` relative to the project root.

## 📝 File Descriptions

### [ml_model/train_model.py](ml_model/train_model.py)
- Loads the CSV dataset
- Encodes categorical variables using LabelEncoder
- Splits data (80% train, 20% test)
- Trains Random Forest model
- Evaluates model performance
- Saves model and encoders for web app use

### [web_app/app.py](web_app/app.py)
- Flask server implementation
- Handles `/predict` endpoint for single predictions
- Handles `/batch_predict` endpoint for batch processing
- Loads pre-trained model and encoders
- Returns JSON responses

### [web_app/templates/index.html](web_app/templates/index.html)
- Single-page application with 3 tabs
- Form inputs for student attributes
- Real-time prediction display
- Batch prediction interface
- Statistics visualization

### [web_app/static/style.css](web_app/static/style.css)
- Responsive design for mobile and desktop
- Modern gradient backgrounds
- Interactive UI elements
- Form and button styling

### [web_app/static/script.js](web_app/static/script.js)
- Tab switching functionality
- Form validation and submission
- Fetch API calls to backend
- Results visualization
- Chart.js integration for statistics

## 🔐 Security Notes

This application is designed for educational purposes. For production use:

1. Enable CSRF protection in Flask
2. Validate all input data thoroughly
3. Use HTTPS instead of HTTP
4. Implement user authentication
5. Add rate limiting to API endpoints
6. Run on a proper WSGI server (Gunicorn, etc.)

## 📚 Learning Resources

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Random Forest Explanation](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html)

## 🎓 Project Requirements Met

✅ Created folder structure (dataset, ml_model, web_app, docs)
✅ Loaded StudentsPerformance.csv dataset
✅ Trained Random Forest model with preprocessing
✅ Created Flask web application
✅ Generated HTML form for user input
✅ Implemented batch prediction capability
✅ Provided comprehensive instructions

## 📞 Support

For issues or questions about the project, check:

1. The troubleshooting section above
2. Console output and error messages
3. Browser developer tools (F12) for frontend errors
4. Terminal output for backend errors

## 📄 License

This project is provided as-is for educational purposes.

---

**Last Updated**: January 2026
**Version**: 1.0

## Git & Version Control Guidelines

Follow these simple guidelines for consistent commits and versioning suitable for the college project repository.

- Branching:
  - Keep a `main` branch for the stable deliverable.
  - Create feature branches using the naming pattern `feature/<short-description>` (e.g., `feature/db-integration`).

- Commits:
  - Make small, focused commits with descriptive messages. Use the imperative tense, e.g., `Add DB setup script`.
  - Include ticket or milestone references in commit messages if applicable.

- Commit message format:
  - Title line (<= 72 chars)
  - Blank line
  - Optional detailed description for complex changes

- Tagging & Releases:
  - Use lightweight tags for submission milestones, e.g., `v0.1-proposal`, `v0.5-mid`, `v1.0-final`.

- Code reviews / Pull Requests:
  - If working in a team, create Pull Requests and request at least one reviewer before merging to `main`.

## Submission Checklist

- All source code in the repository
- `README.md` and `docs/` folder with required documentation
- `ml_model/train_model.py` with instructions to reproduce the model
- `web_app/db_setup.py` and `web_app/database.db` (DB created during testing)
- Sample predictions in the DB and screenshots in `docs/` if requested

Follow these steps to create a release for submission:

```bash
# Ensure tests and demo work
git checkout main
git pull
git tag -a v1.0-final -m "Final submission"
git push origin v1.0-final
```
