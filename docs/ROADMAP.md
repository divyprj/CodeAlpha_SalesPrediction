# Product Roadmap - Sales Prediction using Python

This roadmap outlines the planned future features and updates for the Sales Prediction project.

## Phase 1: Modularization & Stabilization (Completed)
- [x] Structure code into standard Python package under `src/sales_prediction`.
- [x] Implement robust unit tests for data preprocessing and models.
- [x] Configure standard dev scripts (`install.bat`, `run.bat`, `test.bat`, etc.).
- [x] Add GitHub workflow CI setup, dependabot, and community templates.
- [x] Implement error handling and logging.

## Phase 2: Web Interface & Dashboard (Q3 2026)
- [ ] Develop a interactive web dashboard using **Streamlit** to visualize EDA plots dynamically.
- [ ] Provide slider inputs on the web dashboard to allow graphical sales predictions.
- [ ] Package the dashboard in a lightweight **Docker** container.

## Phase 3: Advanced Modeling & Integration (Q4 2026)
- [ ] Add more advanced machine learning models (e.g., XGBoost, Gradient Boosting).
- [ ] Implement hyperparameter tuning using Grid Search / Random Search.
- [ ] Add support for time-series forecasting if time-sequenced sales datasets are uploaded.
- [ ] Create a REST API endpoint (using FastAPI) to serve predictions to external business platforms.
