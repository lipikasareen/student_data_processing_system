
import pandas as pd
import os


# Function to load data from CSV file
def load_csv(path):
    try:
        if not os.path.exists(path):
            print("File not found:", path)
            return None

        df = pd.read_csv(path)

        if df.empty:
            print("File is empty.")
            return None

        print("\nData loaded successfully!")
        return df

    except pd.errors.EmptyDataError:
        print("File is empty.")
        return None

    except Exception as e:
        print("Error loading file:", e)
        return None


# Function to create DataFrame from list of dictionaries
def create_dataframe(records):
    try:
        df = pd.DataFrame(records)
        return df

    except Exception as e:
        print("Error creating DataFrame:", e)
        return None


# Function to display dataset information
def display_data_info(df):
    if df is None:
        print("No data available.")
        return

    print("\n========== DATASET INFORMATION ==========")

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())


# Function to check missing values
def check_missing_values(df):
    if df is not None:
        print("\nMissing Values:")
        print(df.isnull().sum())
