import os
import logging
import pandas as pd
import matplotlib

# Use 'Agg' backend to prevent matplotlib from trying to open GUI windows in non-interactive/CI environments
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import seaborn as sns  # noqa: E402

logger = logging.getLogger(__name__)


def perform_eda(df: pd.DataFrame, output_dir: str) -> None:
    """
    Performs Exploratory Data Analysis and saves visualisations to output_dir.

    Args:
        df (pd.DataFrame): The preprocessed dataset.
        output_dir (str): Directory where the plots will be saved.
    """
    logger.info("Starting EDA. Plots will be saved to: %s", output_dir)
    os.makedirs(output_dir, exist_ok=True)

    # 1. Correlation Heatmap
    plt.figure(figsize=(8, 6))
    corr = df.corr()
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".3f", linewidths=0.5, cbar=True)
    plt.title("Correlation Heatmap: Advertising & Sales")
    heatmap_path = os.path.join(output_dir, "correlation_heatmap.png")
    plt.tight_layout()
    plt.savefig(heatmap_path, dpi=300)
    plt.close()
    logger.info("Saved correlation heatmap to %s", heatmap_path)

    # Log correlation values with sales
    if "sales" in corr:
        logger.info(
            "Correlation with Sales:\n%s", corr["sales"].sort_values(ascending=False)
        )

    # 2. Pairwise Scatter/Regression plots
    features = [col for col in df.columns if col != "sales"]
    num_features = len(features)

    if num_features > 0:
        fig, axes = plt.subplots(
            1, num_features, figsize=(6 * num_features, 5), sharey=True
        )
        # Handle case where there is only 1 feature
        if num_features == 1:
            axes = [axes]

        for i, feature in enumerate(features):
            sns.regplot(
                data=df,
                x=feature,
                y="sales",
                ax=axes[i],
                scatter_kws={"alpha": 0.6, "color": "#2c3e50"},
                line_kws={"color": "#e74c3c", "lw": 2},
            )
            axes[i].set_title(f"Sales vs {feature.upper()} Spend")
            axes[i].set_xlabel(f"{feature.capitalize()} Budget ($K)")
            if i == 0:
                axes[i].set_ylabel("Sales (units)")

        plt.suptitle("Impact of Advertising Budgets on Sales", y=1.02, fontsize=16)
        pairplot_path = os.path.join(output_dir, "advertising_vs_sales.png")
        plt.tight_layout()
        plt.savefig(pairplot_path, dpi=300)
        plt.close()
        logger.info("Saved scatter regression plots to %s", pairplot_path)

    # 3. Distribution of Sales Volume
    plt.figure(figsize=(8, 5))
    sns.histplot(df["sales"], kde=True, color="#2980b9", bins=15)
    plt.title("Distribution of Sales Volume")
    plt.xlabel("Sales Volume")
    plt.ylabel("Frequency")
    dist_path = os.path.join(output_dir, "sales_distribution.png")
    plt.tight_layout()
    plt.savefig(dist_path, dpi=300)
    plt.close()
    logger.info("Saved sales distribution plot to %s", dist_path)
