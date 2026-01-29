# Milestones and Project Plan

## Milestone Plan (Suggested for 7th Semester Project)

1. Week 1: Project Proposal, problem definition, and dataset selection
2. Week 2: Data exploration and preprocessing; initial ML experiments
3. Week 3: Finalize model (Random Forest) and write training script
4. Week 4: Implement Flask backend and minimal frontend
5. Week 5: Add database storage and history view; create db_setup script
6. Week 6: Documentation (report, architecture, UML, literature survey) and UI mockups
7. Week 7: Testing, bug fixes, and polishing UI
8. Week 8: Presentation preparation and final report

## Progress Log (Current State)
- Data: Provided (`dataset/StudentsPerformance.csv`) — completed
- Model training script: Implemented (`ml_model/train_model.py`) — completed
- Flask app with prediction endpoints: Implemented (`web_app/app.py`) — completed
- DB integration & history view: Implemented (`web_app/db_setup.py`, `web_app/database.db`, `web_app/templates/history.html`) — completed
- Documentation: This docs folder is being added — in progress

## Deliverables
- Code repository with all source files
- SQLite DB file with sample prediction entries
- Final report and slides
- Demo of web app showing prediction and history

## Risk & Mitigation
- Risk: Dataset size small → Mitigate by stressing that system is a prototype and suggesting additional data collection.
- Risk: Single-node SQLite limits concurrency → Recommend migrating to a server DB for production.
