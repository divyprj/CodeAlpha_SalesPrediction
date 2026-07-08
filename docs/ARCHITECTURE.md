# System Architecture - Sales Prediction using Python

This document outlines the architecture, data flow, and components of the Sales Prediction application.

## System Overview

The application is built using a modular pipeline architecture in Python. It ingests advertising spend data across three channels (TV, Radio, Newspaper), performs preprocessing and exploratory data analysis (EDA), trains machine learning models, and serves sales predictions via an interactive command-line interface.

## System Architecture Diagram

```mermaid
graph TD
    Data[data/Advertising.csv] --> Preprocessing[src/sales_prediction/data_preprocessing.py]
    Preprocessing --> EDA[src/sales_prediction/eda.py]
    Preprocessing --> Modeling[src/sales_prediction/models.py]
    
    EDA --> Plots[plots/ correlation_heatmap.png, advertising_vs_sales.png, etc.]
    
    Modeling --> TrainSplit[Train/Test Split & Scaling]
    TrainSplit --> LR[Multiple Linear Regression]
    TrainSplit --> RF[Random Forest Regressor]
    
    LR --> Evaluation[Evaluation & Standardized Coefficients]
    RF --> Evaluation
    
    Evaluation --> CLI[src/sales_prediction/cli.py]
    CLI --> User[User Input / Prediction Output]
```

## Component Details

### 1. Data Entry and Preprocessing (`data_preprocessing.py`)
- Reads the input CSV file.
- Drops unnamed index/ID columns.
- Standardizes all columns to lowercase names.
- Filters out invalid rows (missing values, non-numeric values, or negative values).
- Splits the clean dataset into features (`tv`, `radio`, `newspaper`) and the target variable (`sales`).

### 2. Exploratory Data Analysis (`eda.py`)
- Runs statistical visualizations.
- Saves plots under `plots/` to help the user understand distributions and correlations without blocking terminal runs.
- Utilizes the `matplotlib` 'Agg' non-interactive backend to ensure execution safety inside automated scripts or Docker environments.

### 3. Model Pipeline (`models.py`)
- Splits data using an 80/20 train/test split.
- Standardizes features using `StandardScaler` to ensure linear regression coefficients are directly comparable.
- Trains a **Multiple Linear Regression** model for clear feature impact analysis.
- Trains a **Random Forest Regressor** model to capture non-linear interactions and achieve higher prediction accuracy.
- Computes evaluation metrics ($R^2$, MAE, RMSE) and compares models.
- Provides standardized prediction methods.

### 4. User Shell Interface (`cli.py`)
- Provides an interactive input loop.
- Accepts TV, Radio, and Newspaper spend in thousands of dollars ($K).
- Feeds inputs to the trained models and outputs the predicted sales volume in thousand units.
- Safely catches user exceptions (e.g. non-numeric inputs) and allows clean exits.

### 5. Execution Entry Point (`main.py`)
- Orchestrates the components.
- Uses `argparse` to allow CLI flags such as custom data paths (`--data-path`), plots directory (`--plots-dir`), and a non-interactive mode (`--no-interactive`) which is critical for CI/CD checks.
