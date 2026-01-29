# Project Report

## Problem Statement

Many educational institutions need tools to monitor and predict student performance early so that interventions can be timely and targeted. This project builds a Student Performance Prediction System that predicts a student's mathematics score using demographic and educational features (gender, race/ethnicity, parental education, lunch type, and test preparation course). The system provides a web interface for single and batch predictions, stores prediction records in a local SQLite database, and offers simple visualizations to help educators interpret results.

## Objectives

- Develop a reproducible ML pipeline to predict student math scores.
- Provide a minimal web interface for input, prediction, and history viewing.
- Persist predictions to a normalized SQLite database for auditing and analysis.
- Document system architecture, evaluation, and future work per academic project requirements.

## Minimum Deliverables (Walking Skeleton)

- Input form for student attributes (Web UI)
- Random Forest model to predict math scores (`ml_model/train_model.py`)
- Backend prediction endpoint (`/predict`) and batch endpoint (`/batch_predict`)
- SQLite database storage of prediction records (`web_app/database.db`)
- History view (`/history`) to review stored predictions

## Dataset and Features

- Source: `dataset/StudentsPerformance.csv` (included)
- Target: `math_score` (regression, 0-100)
- Features: `gender`, `race_ethnicity`, `parental_level_of_education`, `lunch`, `test_preparation_course`

## Data Preprocessing

- Categorical features encoded using `LabelEncoder` and stored for inference.
- No missing values in the provided dataset; in production add missing-value handling and robust validation.

## Model

- Algorithm: Random Forest Regressor
- Hyperparameters: `n_estimators=100`, `max_depth=15`, `min_samples_split=5`, `min_samples_leaf=2`, `random_state=42`
- Evaluation: Train/Test split with RMSE, MAE, R² metrics printed during training

## Database Schema (Normalized)

- Table: `student_predictions`
  - `id` INTEGER PRIMARY KEY AUTOINCREMENT
  - `gender` TEXT
  - `math_score` REAL
  - `reading_score` REAL
  - `writing_score` REAL
  - `prediction_result` REAL
  - `timestamp` TEXT (UTC)

Notes: For this small project the schema is intentionally simple. If expanded, separate `student` and `prediction` tables with foreign keys are recommended.

## Future Scope

- Add authentication and role-based access control for educators.
- Extend dataset with attendance, assignment scores, and time-series tracking.
- Replace LabelEncoder with saved mapping for robustness and consider one-hot encoding for some algorithms.
- Add model monitoring, drift detection, and scheduled retraining.
- Add richer visualizations and aggregate analytics dashboard.

## Conclusion

This project implements an end-to-end flow from user input to ML prediction and persistence. It is suitable as a departmental project and provides a base for further research or production-grade enhancements.
