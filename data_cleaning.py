
import pandas as pd


def missing_report(df):

    if df is None:
        return

    print("\n========== MISSING VALUES REPORT ==========")
    print(df.isnull().sum())


def clean_data(df, numeric_strategy="mean",
               text_strategy="unknown",
               duplicate_subset=None):

    if df is None:
        return None

    # Preserve original dataset
    clean_df = df.copy()

    rows_before = len(clean_df)

    # Remove duplicate records
    if duplicate_subset:
        clean_df = clean_df.drop_duplicates(
            subset=duplicate_subset,
            keep="first"
        )
    else:
        clean_df = clean_df.drop_duplicates()

    duplicates_removed = rows_before - len(clean_df)

    # Convert subject columns into numeric values
    mark_columns = [
        "maths", "science", "english", "marks"
    ]

    for column in mark_columns:

        if column in clean_df.columns:

            clean_df[column] = pd.to_numeric(
                clean_df[column],
                errors="coerce"
            )

            # Replace marks outside 0-100
            clean_df.loc[
                (clean_df[column] < 0) |
                (clean_df[column] > 100),
                column
            ] = float("nan")

    # Fill missing numerical values
    numeric_columns = clean_df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        if clean_df[column].isnull().any():

            if numeric_strategy == "mean":
                value = clean_df[column].mean()

            elif numeric_strategy == "median":
                value = clean_df[column].median()

            elif numeric_strategy == "zero":
                value = 0

            else:
                continue

            clean_df[column] = clean_df[column].fillna(value)

    # Handle missing text values
    text_columns = clean_df.select_dtypes(
        include="object"
    ).columns

    if text_strategy == "unknown":

        for column in text_columns:
            clean_df[column] = clean_df[column].fillna(
                "Unknown"
            )

    elif text_strategy == "drop":
        clean_df = clean_df.dropna(subset=list(text_columns))

    print("\n========== DATA CLEANING SUMMARY ==========")

    print("Original Rows:", rows_before)
    print("Duplicates Removed:", duplicates_removed)
    print("Remaining Rows:", len(clean_df))

    print("\nMissing Values Before Cleaning:")
    print(df.isnull().sum())

    print("\nMissing Values After Cleaning:")
    print(clean_df.isnull().sum())

    print("\nData Cleaning Completed Successfully!")

    return clean_df
