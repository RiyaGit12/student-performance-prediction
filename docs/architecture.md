# System Architecture

## Overview

The system is a simple web-based ML application composed of four main layers:

- Frontend: Single-page-like HTML interface (`web_app/templates/index.html`) with JavaScript (`web_app/static/script.js`) to submit requests and present results.
- Backend: Flask application (`web_app/app.py`) exposing API endpoints `/predict`, `/batch_predict`, `/history`, and `/health`.
- Database: SQLite file (`web_app/database.db`) containing the `student_predictions` table to persist prediction events.
- ML Model: Pre-trained Random Forest stored as `ml_model/student_performance_model.pkl` with encoders `ml_model/label_encoders.pkl`.

## Component Interaction

1. User fills the frontend form and clicks Predict.
2. Frontend sends a JSON POST to `POST /predict` with categorical fields.
3. Flask endpoint loads label encoders and transforms input into numeric features.
4. Flask endpoint calls the Random Forest model to generate a prediction (math score).
5. Flask stores the prediction record into SQLite `student_predictions` table with a timestamp.
6. Flask returns a JSON response; frontend displays the prediction.

## Deployment Considerations

- Development: Run Flask in debug mode (as provided). `train_model.py` must be executed prior to running the app to ensure the model and encoders exist.
- Production: Use a WSGI server (Gunicorn/uvicorn with ASGI wrapper) and serve static files via a web server (Nginx). Place DB file on persistent storage and secure access.

## Sequence Overview

- Single Prediction Flow: Frontend → Flask `/predict` → Preprocessing → Model.predict → Save to DB → Response → Frontend
- Batch Prediction Flow: Frontend → Flask `/batch_predict` → Loop predictions → Save each to DB → Response → Frontend

## Notes

- The ML model is intentionally lightweight for educational use and quick iteration.
- SQLite is chosen for simplicity; replace with PostgreSQL/MySQL for concurrent, production workloads.
