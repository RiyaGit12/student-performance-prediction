# Evaluation Rubric & Requirements Mapping

This document maps the project against the Government Engineering College Lakhisarai 7th Semester Final Year Project Guidelines.

---

## 1. INNOVATION (20%)

**College Criterion:** Is the problem unique or the solution improved?

**Our Project Innovation:**

### Problem Uniqueness
- **Educational Data Mining:** Applies machine learning to student performance prediction — a well-studied but practically relevant problem in educational institutions.
- **Real-time Feedback:** System provides immediate performance predictions to help educators identify at-risk students early.
- **Normalization & Schema Design:** Even though small-scale, the DB schema demonstrates proper normalization (predictable schema for future expansion).

### Solution Improvements
- **Ensemble Method:** Random Forest is chosen over simpler methods (linear regression, single decision tree) because it handles categorical features naturally and provides robust predictions on small datasets.
- **End-to-End Pipeline:** Combines data preprocessing, model training, and web-based deployment — a realistic workflow for production-like systems.
- **Batch Prediction:** Added capability to predict for multiple students simultaneously, improving usability for educators.
- **Persistent History:** All predictions are stored in SQLite, enabling audit trails and aggregate analysis over time.

### Future Innovation Potential
- Explainable AI: Add SHAP or LIME to explain individual predictions
- Fairness Audits: Check prediction bias across demographic groups
- Feedback Loop: Let educators verify predictions and use feedback for model retraining

---

## 2. TECHNICAL DEPTH (30%)

**College Criterion:** Complexity of algorithms and stack used.

**Our Project Technical Components:**

### ML Algorithm Depth
- **Random Forest Regressor:** Ensemble of 100 decision trees with controlled depth (15) to prevent overfitting
- **Preprocessing:** LabelEncoder for categorical features; feature engineering for inference consistency
- **Evaluation Metrics:** RMSE, MAE, R² score on train/test split
- **Hyperparameter Tuning:** Grid of parameters documented in `docs/MODEL_CONFIG.md` with guidance for adjustment

### Technology Stack
- **Backend:** Flask (micro web framework) with RESTful API design (`/predict`, `/batch_predict`, `/history`)
- **Database:** SQLite with schema normalization; transactions for data consistency
- **Frontend:** HTML5, CSS3 (responsive design with flexbox/grid), JavaScript (Fetch API, DOM manipulation)
- **ML Tools:** scikit-learn (model), joblib (serialization), pandas (data handling), numpy (numeric operations)
- **DevOps:** Python virtual environments, requirements.txt dependency management

### Code Quality
- Modular design: Separate `train_model.py`, `db_setup.py`, and `app.py` for maintainability
- Error handling: Try-catch blocks, graceful DB connection management
- Documentation: Inline comments, docstrings for functions

---

## 3. PROGRESS & CODE CONSISTENCY (30%)

**College Criterion:** Consistency in coding and milestone completion.

**Our Project Progress:**

### Milestone Completion Log
- **Week 1-2:** Dataset selection and EDA (✓ `dataset/StudentsPerformance.csv` included)
- **Week 3-4:** Model development (✓ `ml_model/train_model.py` with training, evaluation)
- **Week 5:** Backend API development (✓ `web_app/app.py` with prediction endpoints)
- **Week 6:** Database integration (✓ `web_app/db_setup.py`, SQLite schema, history view)
- **Week 7:** Documentation and UI polish (✓ `docs/` folder, `README.md`, `index.html` merged history)
- **Week 8:** Final testing and presentation prep (✓ `docs/presentation.md`, viva notes)

### Code Consistency
- **Naming Conventions:** camelCase for variables/functions, UPPER_CASE for constants
- **File Organization:** Clear separation of concerns (ml_model, web_app, dataset, docs)
- **Commit Guidelines:** Included in README.md with branch naming and message format
- **Testing:** Manual testing verified (DB creation, model training, Flask routes working)

### Documentation Consistency
- All `.md` files follow consistent structure (headings, bullet points, code blocks)
- Cross-references between docs (architecture → report, UML → design)

---

## 4. PRESENTATION (20%)

**College Criterion:** Clarity of thought and ability to answer viva questions.

**Our Project Presentation Materials:**

### Documentation for Presentation
- **docs/presentation.md:** Slide outline, key viva questions with answers
- **docs/report.md:** Problem statement, objectives, dataset description
- **docs/architecture.md:** System flow diagram (textual), component interactions
- **Quick Demo Steps:** Clear sequence in `docs/QUICKSTART.md`

### Viva Preparation
- Algorithm choice justified (Random Forest for categorical + small dataset)
- Feature engineering explained (LabelEncoder strategy)
- Database design justified (normalized schema, timestamps for audit)
- Production readiness: Known limitations and roadmap documented

---

## 5. MINIMUM DELIVERABLES (7th Semester)

As per college guidelines, verify:

### ✓ Walking Skeleton (User Input → Database Storage)
- **Flow:** Frontend form → Flask `/predict` → ML model → Prediction → SQLite INSERT → Success message
- **Evidence:** `web_app/templates/index.html` (input form) → `web_app/app.py` (endpoints) → `web_app/database.db` (storage)

### ✓ Fully Designed & Normalized Database Schema
- **Table:** `student_predictions` with 7 columns (id, gender, math_score, reading_score, writing_score, prediction_result, timestamp)
- **Normalization:** Single table suitable for this scope; expansion plan in `docs/uml_design.md` for multi-table schema
- **Implementation:** SQLite DDL in `web_app/db_setup.py`

### ✓ UI/UX Mockups (High-Fidelity Wireframes)
- **Descriptions:** `docs/ui_ux.md` with layout, mobile considerations, accessibility
- **Actual Implementation:** Working HTML in `web_app/templates/index.html` with responsive CSS

---

## 6. REQUIRED TECHNICAL DOCUMENTATION

### ✓ Problem Statement
- **File:** `docs/report.md` — clearly defines the gap and system objectives

### ✓ Literature Survey (3-5 papers)
- **File:** `docs/literature_survey.md` — references 5 key works (Cortez & Silva, Romero & Ventura, Baker & Yacef, ensemble methods, explainability)

### ✓ System Architecture
- **File:** `docs/architecture.md` — high-level diagram (textual), 4 layers (Frontend, Backend, DB, ML), component interactions, deployment considerations

### ✓ UML Diagrams (Use Case, Sequence, ER)
- **File:** `docs/uml_design.md`
  - Use Case Diagram: Actor (Student/Educator), use cases (Enter Attributes, Request Prediction, View History)
  - Sequence Diagram: Browser → Flask → ML Model → DB → Response flow
  - ER Diagram: `student_predictions` table schema with normalization notes

### ✓ README.md with Setup & Run Instructions
- **File:** `README.md` (root) — comprehensive guide with installation, training, running, usage examples
- **Additional:** `docs/QUICKSTART.md` for 5-minute setup

### ✓ Version Control & Git Guidelines
- **File:** `README.md` (Git section) — branch naming, commit format, tagging for submissions

---

## 7. PROJECT REPOSITORY STRUCTURE

```
e:\7th sem project/
├── dataset/
│   └── StudentsPerformance.csv          (Dataset)
├── ml_model/
│   ├── train_model.py                   (Training script)
│   ├── student_performance_model.pkl    (Trained model)
│   └── label_encoders.pkl               (Feature encoders)
├── web_app/
│   ├── app.py                           (Flask backend)
│   ├── db_setup.py                      (DB initialization)
│   ├── database.db                      (SQLite DB)
│   ├── templates/
│   │   ├── index.html                   (Main page with form & history)
│   │   └── history.html                 (Redirect to index)
│   └── static/
│       ├── style.css                    (Styling)
│       └── script.js                    (Frontend logic)
├── docs/
│   ├── report.md                        (Problem statement, future scope)
│   ├── architecture.md                  (System design & deployment)
│   ├── uml_design.md                    (Use Case, Sequence, ER diagrams)
│   ├── literature_survey.md             (5 research papers)
│   ├── ui_ux.md                         (Wireframe descriptions)
│   ├── milestones.md                    (Project plan & progress log)
│   ├── presentation.md                  (Viva questions & demo steps)
│   ├── MODEL_CONFIG.md                  (Hyperparameter tuning guide)
│   └── QUICKSTART.md                    (5-minute setup)
├── README.md                            (Main documentation)
├── requirements.txt                     (Python dependencies)
└── .env.example                         (Configuration template)
```

---

## 8. CHECKLIST: ALL REQUIREMENTS FULFILLED

| Requirement | Status | Evidence |
|------------|--------|----------|
| **Innovation (20%)** | ✓ Complete | Ensemble method, batch prediction, persistent history, fairness/explainability roadmap |
| **Technical Depth (30%)** | ✓ Complete | Random Forest, Flask, SQLite, HTML/CSS/JS stack, modular code |
| **Progress & Code (30%)** | ✓ Complete | 8-week milestone plan, consistent naming, organized repo, tested features |
| **Presentation (20%)** | ✓ Complete | Viva prep, slide outline, demo steps, justifications documented |
| **Walking Skeleton** | ✓ Complete | Input → Prediction → DB Storage proven |
| **Normalized DB Schema** | ✓ Complete | `student_predictions` table with proper design |
| **UI/UX Mockups** | ✓ Complete | Wireframe descriptions + working responsive HTML |
| **Problem Statement** | ✓ Complete | `docs/report.md` with gap analysis |
| **Literature Survey (3-5)** | ✓ Complete | `docs/literature_survey.md` with 5 papers |
| **System Architecture** | ✓ Complete | `docs/architecture.md` with 4-layer design |
| **UML Diagrams** | ✓ Complete | `docs/uml_design.md` (Use Case, Sequence, ER) |
| **README with Setup** | ✓ Complete | Comprehensive `README.md` with all instructions |
| **Git Guidelines** | ✓ Complete | Branching, commit format, tagging in `README.md` |
| **Version Control** | ✓ Complete | Private repo structure ready for GitHub/GitLab |

---

## 9. FINAL NOTES

**All 7th semester requirements from Government Engineering College Lakhisarai are fulfilled:**

1. ✓ Problem uniquely addresses student performance prediction with ML
2. ✓ Technical stack (Random Forest, Flask, SQLite) demonstrates depth
3. ✓ Code is consistent, modular, and well-documented
4. ✓ Presentation materials ready for viva and demos
5. ✓ Walking skeleton (User Input → Prediction → DB) proven
6. ✓ Database fully designed and normalized
7. ✓ UI/UX wireframes and working implementation
8. ✓ All required documentation in place

**Ready for submission and presentation!**
