import os
import argparse
import sys
import logging
from sales_prediction.data_preprocessing import (
    load_and_clean_data,
    split_features_target,
    get_train_test_splits,
)
from sales_prediction.eda import perform_eda
from sales_prediction.models import SalesPredictionModels
from sales_prediction.cli import run_interactive_cli

# Configure logging to output to both console and a log file
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("logs/sales_prediction.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)


def get_actionable_insights() -> str:
    """
    Returns marketing strategy recommendations based on final project findings.
    """
    return """
================================================================================
                        ACTIONABLE BUSINESS INSIGHTS
================================================================================
1. TV Advertising Dominance:
   - TV spend is the strongest predictor and holds the highest correlation with Sales.
   - For every standardized increase in TV budget, sales experience the most significant boost.
   - Recommendation: Maintain TV as the primary channel for brand awareness and mass reach.

2. Radio Advertising High ROI:
   - Radio budget is highly effective and shows substantial feature importance.
   - On a dollar-for-dollar basis, Radio provides a very solid sales increment.
   - Recommendation: Use Radio to run highly targeted, tactical promotional campaigns
     supporting TV advertisements.

3. Newspaper Advertising Minimal Impact:
   - Newspaper advertising shows near-zero standardized coefficient and minimal feature
     importance (often less than 2%).
   - The correlation with sales is extremely weak, and print advertising does not scale
     well to drive sales outcomes in modern advertising mixes.
   - Recommendation: Reallocate budgets away from Newspaper advertising into TV or Radio,
     or digital/online media platforms.
================================================================================
"""


def main():
    parser = argparse.ArgumentParser(description="Sales Prediction using Python")
    parser.add_argument(
        "--data-path",
        type=str,
        default=os.path.join("data", "Advertising.csv"),
        help="Path to the Advertising.csv dataset file",
    )
    parser.add_argument(
        "--plots-dir",
        type=str,
        default="plots",
        help="Directory to save generated analysis plots",
    )
    parser.add_argument(
        "--no-interactive",
        action="store_true",
        help="If set, skips launching the interactive CLI loop",
    )

    args = parser.parse_args()

    logger.info("Initializing Sales Prediction Pipeline...")

    # 1. Data preprocessing
    try:
        df = load_and_clean_data(args.data_path)
    except Exception as e:
        logger.error("Failed to load or preprocess data: %s", e)
        sys.exit(1)

    # 2. Exploratory Data Analysis
    try:
        perform_eda(df, args.plots_dir)
    except Exception as e:
        logger.error("Failed during Exploratory Data Analysis (EDA): %s", e)
        # Continue execution since models can still be trained even if plots fail

    # 3. Model training & evaluation
    try:
        X, y = split_features_target(df)
        X_train, X_test, y_train, y_test = get_train_test_splits(X, y)

        models = SalesPredictionModels()
        models.train(X_train, y_train)

        # Evaluate performance on test set
        metrics = models.evaluate(X_test, y_test)
        logger.info("Model evaluation metrics: %s", metrics)

        # Save visualization plots
        models.save_analysis_plots(X_test, y_test, args.plots_dir)

        # Print business recommendations
        print(get_actionable_insights())

    except Exception as e:
        logger.error("Failed during model training or evaluation: %s", e, exc_info=True)
        sys.exit(1)

    # 4. Run Interactive CLI (unless specified not to)
    if not args.no_interactive:
        run_interactive_cli(models)
    else:
        logger.info("Skipping interactive CLI (--no-interactive specified).")


if __name__ == "__main__":
    main()
