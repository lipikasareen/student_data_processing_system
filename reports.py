
import os
import pandas as pd


# Create output folder
def create_output_folder():
    os.makedirs("output", exist_ok=True)


# Generate Student Performance Report
def student_performance_report(df):

    if df is None:
        print("Student data not available.")
        return

    create_output_folder()

    df.to_csv(
        "output/student_performance_report.csv",
        index=False
    )

    print("\nStudent Performance Report Generated!")


# Generate Business Sales Report
def business_sales_report(df):

    if df is None:
        print("Sales data not available.")
        return

    create_output_folder()

    df = df.copy()

    # Calculate revenue after discount
    df["revenue"] = (
        df["quantity"] *
        df["unit_price"] *
        (1 - df["discount_rate"])
    )

    # Calculate total cost
    df["total_cost"] = (
        df["quantity"] *
        df["unit_cost"]
    )

    # Calculate profit
    df["profit"] = (
        df["revenue"] -
        df["total_cost"]
    )

    print("\n========== BUSINESS SALES REPORT ==========")

    print("Total Revenue:", df["revenue"].sum())
    print("Total Cost:", df["total_cost"].sum())
    print("Total Profit:", df["profit"].sum())
    print("Total Quantity Sold:", df["quantity"].sum())

    # Category-wise sales
    print("\nCategory-wise Revenue:")
    print(df.groupby("category")["revenue"].sum())

    # Product-wise sales
    print("\nProduct-wise Revenue:")
    print(df.groupby("product")["revenue"].sum())

    # Payment method analysis
    print("\nPayment Method Count:")
    print(df["payment_method"].value_counts())

    df.to_csv(
        "output/business_sales_report.csv",
        index=False
    )

    print("\nBusiness Sales Report Generated!")


# Generate Data Quality Report
def data_quality_report(original_df, clean_df):

    if original_df is None or clean_df is None:
        print("Data not available for quality report.")
        return

    create_output_folder()

    # Use only original columns for comparison
    original_columns = original_df.columns

    cleaned_original_columns = clean_df.reindex(
        columns=original_columns
    )

    report = pd.DataFrame({
        "Column": original_columns,
        "Missing Values Before": (
            original_df.isnull().sum().values
        ),
        "Missing Values After": (
            cleaned_original_columns.isnull().sum().values
        )
    })

    print("\n========== DATA QUALITY REPORT ==========")

    print(report)

    print("\nOriginal Row Count:", len(original_df))
    print("Cleaned Row Count:", len(clean_df))
    print("Duplicate Records Removed:",
          len(original_df) - len(clean_df))

    report.to_csv(
        "output/data_quality_report.csv",
        index=False
    )

    print("\nData Quality Report Generated!")


# Generate All Reports
def generate_all_reports(original_df, clean_df, sales_df):

    print("\n========== GENERATING REPORTS ==========")

    student_performance_report(clean_df)

    business_sales_report(sales_df)

    data_quality_report(original_df, clean_df)

    print("\n========================================")
    print("ALL REPORTS GENERATED SUCCESSFULLY!")
    print("========================================")
