# UML Design

This document contains descriptions and textual representations of the UML diagrams required for the project.

## Use Case Diagram (Description)

Actors:
- Student (or Educator) — interacts with the web UI to request predictions.
- System Administrator — sets up the model and DB and reviews history.

Use Cases:
- Enter Student Attributes
- Request Prediction
- View Prediction Result
- Store Prediction in Database
- View Prediction History
- Train/Update Model (Admin)

The use case diagram shows `Student` invoking `Enter Student Attributes` and `Request Prediction`, which leads to `View Prediction Result`. `System` performs `Store Prediction in Database`. `System Administrator` can `Train/Update Model`.

## Sequence Diagram (Description)

Participants:
- Browser (Frontend)
- Flask App (Backend)
- ML Model (Serialized object loaded by Flask)
- SQLite DB

Flow for Single Prediction:
1. Browser -> Flask App: POST /predict with JSON payload
2. Flask App: Validate & preprocess input
3. Flask App -> ML Model: predict(features)
4. ML Model -> Flask App: predicted_value
5. Flask App -> SQLite DB: INSERT student_predictions(...)
6. Flask App -> Browser: JSON response with prediction

## ER Diagram (Design)

Entities:
1. student_predictions
   - id (PK)
   - gender
   - math_score
   - reading_score
   - writing_score
   - prediction_result
   - timestamp

ER Notes:
- For normalization in a larger system, split `student` and `prediction` as:
  - `students` (student_id PK, gender, race_ethnicity, parental_education, lunch, test_prep)
  - `predictions` (prediction_id PK, student_id FK -> students.student_id, math_score, reading_score, writing_score, prediction_result, timestamp)

This ER design supports many predictions per student and avoids duplicating student demographic data.
