
import pandas as pd


# Calculate total marks
def calculate_total(df):

    subjects = ["maths", "science", "english"]

    if all(col in df.columns for col in subjects):
        df["total_marks"] = df[subjects].sum(axis=1)

    elif "marks" in df.columns:
        df["total_marks"] = df["marks"]

    else:
        print("Marks columns not found.")

    return df


# Calculate average marks
def calculate_average(df):

    subjects = ["maths", "science", "english"]

    if all(col in df.columns for col in subjects):
        df["average_marks"] = df[subjects].mean(axis=1)

    elif "marks" in df.columns:
        df["average_marks"] = df["marks"]

    return df


# Calculate percentage
def calculate_percentage(df):

    subjects = ["maths", "science", "english"]

    if all(col in df.columns for col in subjects):
        df["percentage"] = (
            df[subjects].sum(axis=1) / 300
        ) * 100

    elif "marks" in df.columns:
        df["percentage"] = df["marks"]

    return df


# Assign grades
def assign_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 35:
        return "E"
    else:
        return "F"


# Calculate pass or fail
def calculate_result(df):

    df["grade"] = df["percentage"].apply(assign_grade)

    df["result"] = df["percentage"].apply(
        lambda x: "Pass" if x >= 35 else "Fail"
    )

    return df


# Group data by department
def department_analysis(df):

    if "department" not in df.columns:
        print("Department column not available.")
        return None

    result = df.groupby("department")[
        "percentage"
    ].mean()

    print("\nDepartment-wise Average Percentage:")
    print(result)

    return result


# Sort students by percentage
def sort_students(df):

    return df.sort_values(
        by="percentage",
        ascending=False
    )


# Generate pivot table
def create_pivot_table(df):

    if "department" in df.columns and "grade" in df.columns:

        pivot = pd.pivot_table(
            df,
            index="department",
            columns="grade",
            values="percentage",
            aggfunc="mean",
            fill_value=0
        )

        print("\n========== PIVOT TABLE ==========")
        print(pivot)

        return pivot

    return None


# Complete Pandas analysis
def perform_pandas_analysis(df):

    if df is None:
        return None

    df = df.copy()

    df = calculate_total(df)
    df = calculate_average(df)
    df = calculate_percentage(df)
    df = calculate_result(df)

    print("\n========== STUDENT ANALYSIS ==========")
    print(df)

    department_analysis(df)

    sorted_df = sort_students(df)

    print("\n========== RANKING ==========")
    print(sorted_df)

    create_pivot_table(df)

    print("\nPandas analysis completed successfully!")

    return df
