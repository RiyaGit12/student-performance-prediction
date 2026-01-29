# Presentation & Viva Preparation Notes

## Slide Outline
1. Title Slide: Project name, authors, and guide
2. Problem Statement & Motivation
3. Dataset & Features
4. System Architecture (diagram & flow)
5. Model Selection & Results (metrics)
6. Web App Demo (screenshots or live demo)
7. Database & Persistence
8. Evaluation, Future Work & Conclusion
9. Acknowledgements

## Key Viva Questions (and suggested answers)
- Q: Why choose Random Forest?
  - A: Robust to small-to-medium tabular datasets, handles categorical features well after encoding, and offers feature importance.

- Q: How do you handle categorical variables?
  - A: Used LabelEncoder for the prototype and stored encoders for consistent inference; for some algorithms one-hot encoding could be used.

- Q: How would you move this system to production?
  - A: Use a WSGI server (Gunicorn), deploy behind Nginx, migrate DB to PostgreSQL, add authentication, and containerize with Docker.

- Q: How do you ensure model fairness and avoid bias?
  - A: Evaluate model performance across sensitive groups, apply fairness-aware preprocessing or constraint-based methods, and involve domain stakeholders.

- Q: What are limitations of your work?
  - A: Small dataset, limited features, no time-series tracking, and single-model evaluation in prototype.

## Demo Checklist
- Train model and verify `ml_model/student_performance_model.pkl` exists
- Run `python web_app/db_setup.py` to ensure DB/table created
- Start app: `python web_app/app.py`
- Demonstrate: single prediction → show `/history`

Good luck with the presentation — keep answers concise and show live demo steps clearly.
