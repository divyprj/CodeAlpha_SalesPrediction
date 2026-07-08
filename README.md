# Sales Prediction using Python

[![Python CI](https://github.com/CodeAlpha/CodeAlpha_SalesPrediction/actions/workflows/ci.yml/badge.svg)](https://github.com/CodeAlpha/CodeAlpha_SalesPrediction/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A production-ready, modular Machine Learning pipeline in Python that predicts sales volume based on advertising budgets spent on TV, Radio, and Newspaper.

---

## Table of Contents
- [Project Description](#project-description)
- [Features](#features)
- [Architecture Overview](#architecture-overview)
- [Tech Stack](#tech-stack)
- [Folder Structure](#folder-structure)
- [Installation](#installation)
- [Running Locally](#running-locally)
- [Production Deployment](#production-deployment)
- [Database/Data Structure](#databasedata-structure)
- [Usage Examples](#usage-examples)
- [Screenshots & Demo](#screenshots--demo)
- [Performance & Security Notes](#performance--security-notes)
- [Future Roadmap](#future-roadmap)
- [Troubleshooting & FAQ](#troubleshooting--faq)
- [License & Credits](#license--credits)
- [Contact](#contact)

---

## Project Description

This project implements a complete, professional machine learning pipeline to analyze how changes in advertising budgets impact product sales and forecast future sales outcomes. By comparing Multiple Linear Regression and Random Forest Regressor models, the pipeline offers both standard interpretation (feature coefficients) and high-accuracy predictions.

## Features

- **Robust Preprocessing**: Automatic duplicate removal, NaN cleaning, and validation filters to strip invalid or negative values.
- **Exploratory Data Analysis (EDA)**: Dynamic creation of correlation heatmaps, pairwise regression plots, and sales distribution graphs.
- **Dual Modeling**: Implementation of Multiple Linear Regression (for standardized coefficient impact analysis) and Random Forest Regressor (for optimal prediction accuracy).
- **Interactive CLI tool**: Allows real-time user inputs to forecast sales.
- **Automated Windows Scripts**: One-command scripts for setup, execution, testing, linting, and formatting.
- **Production-Ready CI/CD**: Full GitHub Actions configuration to test, format, and lint code on every pull request.

---

## Architecture Overview

The system uses a clean modular structure. Data flows from raw CSV storage, through validations, into automated plotting and dual model estimators, and is served by an interactive console client.

```mermaid
graph TD
    Data[data/Advertising.csv] --> Preprocessing[src/sales_prediction/data_preprocessing.py]
    Preprocessing --> EDA[src/sales_prediction/eda.py]
    Preprocessing --> Modeling[src/sales_prediction/models.py]
    EDA --> Plots[plots/ correlation_heatmap.png, etc.]
    Modeling --> LR[Multiple Linear Regression]
    Modeling --> RF[Random Forest Regressor]
    LR --> CLI[src/sales_prediction/cli.py]
    RF --> CLI
    CLI --> User[User Interface]
```

For a detailed walkthrough, check [ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## Tech Stack

- **Core Language**: Python 3.8+
- **Data Engineering**: Pandas, NumPy
- **Machine Learning**: Scikit-Learn (StandardScaler, LinearRegression, RandomForestRegressor)
- **Visualisation**: Matplotlib, Seaborn
- **Testing Framework**: Pytest
- **Formatters & Linters**: Black, Flake8

---

## Folder Structure

```
CodeAlpha_SalesPrediction/
├── .github/                 # GitHub workflows & templates
│   ├── ISSUE_TEMPLATE/      # Issue templates
│   ├── workflows/           # CI pipelines
│   └── PULL_REQUEST_TEMPLATE.md
├── data/                    # Dataset storage
│   └── Advertising.csv
├── docs/                    # Detailed documentation
│   ├── ARCHITECTURE.md
│   ├── DEPLOYMENT.md
│   └── ROADMAP.md
├── plots/                   # Saved visualization plots (generated)
├── src/                     # Source code
│   └── sales_prediction/
│       ├── __init__.py
│       ├── cli.py
│       ├── data_preprocessing.py
│       ├── eda.py
│       ├── main.py
│       └── models.py
├── tests/                   # Test suite
│   ├── __init__.py
│   ├── test_data_preprocessing.py
│   └── test_models.py
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── install.bat              # Script to set up virtual env & packages
├── run.bat                  # Script to run the pipeline
├── test.bat                 # Script to execute tests
├── format.bat               # Script to format code with black
├── lint.bat                 # Script to check code style with flake8
├── uninstall.bat            # Script to delete virtual env
└── requirements.txt
```

---

## Installation

### Prerequisites
Make sure Python 3.8 or higher is installed and added to your system `PATH`.

### One-Command Installation
Double-click `install.bat` in the root folder, or execute it in your terminal:
```cmd
install.bat
```
This automatically creates a Python virtual environment (`.venv`), upgrades `pip`, and installs all dependencies.

---

## Running Locally

### Interactive CLI Tool
Double-click `run.bat` or run:
```cmd
run.bat
```
This runs the entire ML pipeline: prints model metrics, saves visualisations to the `plots/` directory, and launches the interactive command-line prediction tool.

### Non-Interactive Pipeline (for Automated Runs)
Run the script passing the `--no-interactive` flag:
```bash
.venv\Scripts\python src/sales_prediction/main.py --no-interactive
```

---

## Production Deployment

This project can be containerized using Docker or run in automated server environments. For a full deployment guide, see [DEPLOYMENT.md](docs/DEPLOYMENT.md).

---

## Database/Data Structure

The application reads from `data/Advertising.csv`. It contains 200 observation rows:

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `tv` | Float | TV advertising budget (in thousands of dollars) |
| `radio` | Float | Radio advertising budget (in thousands of dollars) |
| `newspaper` | Float | Newspaper advertising budget (in thousands of dollars) |
| `sales` | Float | Sales volume (in thousands of units) - **Target variable** |

---

## Usage Examples

### Python API Usage
You can import the module components in your own Python projects:

```python
from sales_prediction.data_preprocessing import load_and_clean_data, split_features_target
from sales_prediction.models import SalesPredictionModels

# Load and clean data
df = load_and_clean_data("data/Advertising.csv")
X, y = split_features_target(df)

# Train and predict
models = SalesPredictionModels()
models.train(X, y)
pred_lr, pred_rf = models.predict(150.0, 22.0, 12.0)
print(f"Random Forest Prediction: {pred_rf:.2f}K units")
```

---

## Screenshots & Demo

### 1. Interactive Console CLI Run
```
==================================================
1. DATA LOADING & PREPROCESSING
==================================================
Dataset loaded successfully. Shape: (200, 5)
...
==================================================
3. MODEL TRAINING & EVALUATION
==================================================
Random Forest Regressor Performance:
  R-squared (R²): 0.9814
  Mean Absolute Error (MAE): 0.6200
  Root Mean Squared Error (RMSE): 0.7901
...
==================================================
INTERACTIVE SALES PREDICTION TOOL
==================================================
Enter advertising budgets in thousands of dollars:
  TV Advertising Budget ($K): 150
  Radio Advertising Budget ($K): 22
  Newspaper Advertising Budget ($K): 12

Predictions:
  -> Random Forest Model Predicted Sales: 14.85 thousand units
  -> Linear Regression Model Predicted Sales: 13.92 thousand units
```

### 2. Output Graphs (Saved in `plots/`)
- `correlation_heatmap.png`: Correlation matrix heatmap.
- `advertising_vs_sales.png`: Pairwise scatter plots with regression lines.
- `predictions_comparison.png`: Actual vs Predicted Sales scatter plot.
- `feature_impact.png`: Feature Coefficients and Importance comparisons.

---

## Performance & Security Notes

- **Matplotlib Safety**: By employing the non-interactive `Agg` backend, the system prevents thread blocks or X11 window connection failures in containerized deployments.
- **Zero Hardcoded Secrets**: This application does not connect to external databases or require APIs, ensuring zero risk of credential leaks.
- **Validation**: All inputs are checked to ensure non-numeric values or negative spend values are handled before feeding the models.

---

## Future Roadmap

- **Interactive Dashboard**: Build a Streamlit dashboard.
- **Dockerization**: Create a Dockerfile for deployment.
- **FastAPI Endpoint**: Expose a REST API prediction route.
- For detail, see [ROADMAP.md](docs/ROADMAP.md).

---

## Troubleshooting & FAQ

**Q: Running `run.bat` throws a python command error.**
A: Ensure Python 3.8+ is installed on your computer and is added to your Windows environment PATH variables.

**Q: I get package installation errors during `install.bat`.**
A: Open the command prompt in the project root directory and run `python -m pip install --upgrade pip` manually, then try `install.bat` again.

---

## License & Credits

- This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
- Dataset originally sourced from [Kaggle bumba5341/advertisingcsv](https://www.kaggle.com/datasets/bumba5341/advertisingcsv).

---

## Contact

**Project Maintainers**
- Email: support@codealpha.com
- GitHub: [https://github.com/CodeAlpha](https://github.com/CodeAlpha)
