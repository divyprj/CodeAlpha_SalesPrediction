import logging
from sales_prediction.models import SalesPredictionModels

logger = logging.getLogger(__name__)


def run_interactive_cli(models: SalesPredictionModels) -> None:
    """
    Launches an interactive CLI to let users input budgets and get predictions.
    """
    print("\n" + "=" * 50)
    print("INTERACTIVE SALES PREDICTION TOOL")
    print("=" * 50)
    print(
        "Uses the trained Random Forest model (higher accuracy) and Linear Regression model."
    )
    print(
        "Enter advertising budgets in thousands of dollars (e.g., 150 for $150,000 budget)."
    )
    print("Type 'quit' or 'exit' to exit the application.")

    while True:
        try:
            print("\nEnter budget details:")

            tv_input = input("  TV Advertising Budget ($K): ").strip()
            if tv_input.lower() in ["quit", "exit"]:
                break
            tv = float(tv_input)

            radio_input = input("  Radio Advertising Budget ($K): ").strip()
            if radio_input.lower() in ["quit", "exit"]:
                break
            radio = float(radio_input)

            news_input = input("  Newspaper Advertising Budget ($K): ").strip()
            if news_input.lower() in ["quit", "exit"]:
                break
            newspaper = float(news_input)

            # Predict
            pred_lr, pred_rf = models.predict(tv, radio, newspaper)

            print("\nPredictions:")
            print(
                f"  -> Random Forest Model Predicted Sales: {pred_rf:.2f} thousand units"
            )
            print(
                f"  -> Linear Regression Model Predicted Sales: {pred_lr:.2f} thousand units"
            )

        except ValueError:
            print("[Error] Please enter valid numeric values for the budgets.")
        except Exception as e:
            print(f"[Error] An unexpected error occurred: {e}")
            logger.error("CLI Predict Error", exc_info=True)

    print("\nExiting Interactive Sales Prediction Tool. Goodbye!")
