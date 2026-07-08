import os
import logging
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# Setup logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def load_and_clean_data(filepath: str) -> pd.DataFrame:
    """
    Loads and cleans the advertising dataset.

    Args:
        filepath (str): Path to the CSV dataset.

    Returns:
        pd.DataFrame: Cleaned DataFrame.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If dataset columns are incorrect.
    """
    logger.info("Loading dataset from: %s", filepath)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset file not found at: {filepath}")

    df = pd.read_csv(filepath)
    logger.info("Loaded dataset with shape: %s", df.shape)

    # 1. Drop unnecessary index columns
    unnamed_cols = [col for col in df.columns if "Unnamed" in col or col == ""]
    if unnamed_cols:
        logger.info("Dropping unnamed index columns: %s", unnamed_cols)
        df = df.drop(columns=unnamed_cols)
    elif (
        df.columns[0] == df.columns[0]
        and df.iloc[:, 0].dtype in ["int64", "int32"]
        and (df.iloc[:, 0] == np.arange(1, len(df) + 1)).all()
    ):
        first_col = df.columns[0]
        logger.info("Dropping sequential ID column: %s", first_col)
        df = df.drop(columns=[first_col])

    # Standardize column names (strip whitespace and convert to lowercase)
    df.columns = [col.strip().lower() for col in df.columns]

    # Validate expected columns are present
    expected_cols = {"tv", "radio", "newspaper", "sales"}
    actual_cols = set(df.columns)
    if not expected_cols.issubset(actual_cols):
        raise ValueError(
            f"Dataset is missing required columns. Expected {expected_cols}, got {actual_cols}"
        )

    # 2. Check and clean missing values
    missing_counts = df.isnull().sum()
    if missing_counts.any():
        logger.warning("Missing values detected: \n%s", missing_counts)
        logger.info("Dropping rows with missing values...")
        df = df.dropna()

    # 3. Check and remove duplicates
    duplicate_count = df.duplicated().sum()
    if duplicate_count > 0:
        logger.warning(
            "Found %d duplicate rows. Removing duplicates...", duplicate_count
        )
        df = df.drop_duplicates()

    # 4. Data validation (ensure non-negative spend and sales)
    numeric_cols = ["tv", "radio", "newspaper", "sales"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows that failed numeric conversion
    if df.isnull().sum().any():
        logger.warning("Found non-numeric entries. Cleaning rows...")
        df = df.dropna()

    # Verify values are non-negative
    negative_rows = (df[numeric_cols] < 0).any(axis=1).sum()
    if negative_rows > 0:
        logger.warning(
            "Found %d rows with negative advertising spend or sales. Filtering out...",
            negative_rows,
        )
        df = df[(df[numeric_cols] >= 0).all(axis=1)]

    logger.info("Preprocessing complete. Final shape: %s", df.shape)
    return df


def split_features_target(df: pd.DataFrame, target_col: str = "sales"):
    """
    Splits the dataframe into features (X) and target (y).
    """
    if target_col not in df.columns:
        raise ValueError(
            f"Target column '{target_col}' not found in dataframe columns: {list(df.columns)}"
        )

    features = [col for col in df.columns if col != target_col]
    X = df[features]
    y = df[target_col]
    return X, y


def get_train_test_splits(
    X: pd.DataFrame, y: pd.Series, test_size: float = 0.2, random_state: int = 42
):
    """
    Splits features and target into train and test sets.
    """
    return train_test_split(X, y, test_size=test_size, random_state=random_state)
