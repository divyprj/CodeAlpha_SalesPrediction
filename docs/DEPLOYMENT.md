# Deployment Guide - Sales Prediction using Python

This guide explains how to deploy the Sales Prediction application for production use.

## 1. Local Production Execution

For local deployment, use the packaged virtual environment scripts:

```bash
# Initialize and install production dependencies
install.bat

# Run the pipeline and interactive prediction CLI
run.bat
```

For non-interactive pipeline execution (e.g. running in an automated cron job or scheduled task):
```bash
.venv\Scripts\python src/sales_prediction/main.py --no-interactive --data-path data/Advertising.csv
```

## 2. Docker Deployment (Recommended for API/Web Dashboard)

To containerize the application (e.g. for future Streamlit or API deployment), use the following configurations:

### Create a Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src
COPY data/ ./data

# Command to run the pipeline non-interactively
CMD ["python", "src/sales_prediction/main.py", "--no-interactive"]
```

### Build and Run Docker
```bash
# Build image
docker build -t sales-prediction:latest .

# Run container
docker run --rm -v $(pwd)/plots:/app/plots sales-prediction:latest
```

## 3. CI/CD Deployment

We include a GitHub Actions workflow in `.github/workflows/ci.yml`. On every push or pull request to the `main` or `master` branch, the workflow will automatically:
1. Spin up an Ubuntu container.
2. Setup Python 3.11.
3. Install dependencies from `requirements.txt`.
4. Run formatting checks using `black`.
5. Run linting checks using `flake8`.
6. Run the unit test suite via `pytest`.
