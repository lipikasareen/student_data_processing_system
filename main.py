
import os

from data_loader import (
    load_csv,
    display_data_info,
    check_missing_values
)

from data_cleaning import clean_data

from collection_ops import (
    store_records,
    display_collections
)

from numpy_analysis import perform_numpy_analysis

from pandas_analysis import perform_pandas_analysis

from reports import generate_all_reports


def main():

    print("\n==========================================")
    print(" STUDENT AND BUSINESS DATA PROCESSING")
    print("       AND ANALYTICAL REPORTING SYSTEM")
    print("==========================================")

    # STEP 1: Load Student Dataset
    student_path = os.path.join("data", "students.csv")

    original_df = load_csv(student_path)

    if original_df is None:
        print("Student dataset not found!")
        return

    # STEP 2: Display Student Information
    display_data_info(original_df)
    check_missing_values(original_df)

    # STEP 3: Clean Student Data
    print("\n========== STUDENT DATA CLEANING ==========")

    clean_df = clean_data(
        original_df,
        numeric_strategy="mean",
        text_strategy="unknown",
        duplicate_subset=["student_id"]
    )

    if clean_df is None:
        return

    # STEP 4: Python Collections
    print("\n========== COLLECTIONS ANALYSIS ==========")

    records = store_records(clean_df)
    display_collections(records)

    # STEP 5: NumPy Analysis
    print("\n========== NUMPY ANALYSIS ==========")

    subject_columns = [
        "maths",
        "science",
        "english"
    ]

    for column in subject_columns:
        perform_numpy_analysis(clean_df, column)

    # STEP 6: Pandas Analysis
    print("\n========== PANDAS ANALYSIS ==========")

    analyzed_df = perform_pandas_analysis(clean_df)

    # STEP 7: Load Business Sales Dataset
    print("\n========== BUSINESS SALES ANALYSIS ==========")

    sales_path = os.path.join("data", "sales.csv")

    sales_df = load_csv(sales_path)

    if sales_df is None:
        print("Sales dataset not found!")
        return

    print("\nSales Dataset:")
    display_data_info(sales_df)

    # STEP 8: Generate All Reports
    generate_all_reports(
        original_df,
        analyzed_df,
        sales_df
    )

    print("\n==========================================")
    print(" PROJECT EXECUTED SUCCESSFULLY!")
    print("==========================================")


if __name__ == "__main__":
    main()
