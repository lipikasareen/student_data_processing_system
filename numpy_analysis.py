
import numpy as np


# Convert data into NumPy array
def convert_to_array(data, column):
    values = data[column].to_numpy(dtype=float)
    return values


# Calculate basic statistical values
def calculate_statistics(data, column):

    arr = convert_to_array(data, column)

    print("\n========== NUMPY STATISTICS ==========")

    print("Mean:", np.mean(arr))
    print("Median:", np.median(arr))
    print("Minimum:", np.min(arr))
    print("Maximum:", np.max(arr))
    print("Standard Deviation:", np.std(arr))
    print("Variance:", np.var(arr))

    return arr


# Calculate statistics using axis
def axis_analysis(data):

    arr = data.select_dtypes(
        include="number"
    ).to_numpy(dtype=float)

    print("\n========== AXIS ANALYSIS ==========")

    print("Column-wise Mean:")
    print(np.mean(arr, axis=0))

    print("\nRow-wise Mean:")
    print(np.mean(arr, axis=1))


# Filter values using NumPy where
def filter_values(arr):

    result = np.where(arr >= 40, "Pass", "Fail")

    print("\n========== NUMPY WHERE ==========")
    print(result)

    return result


# Restrict values using clip
def clip_values(arr):

    result = np.clip(arr, 0, 100)

    print("\n========== NUMPY CLIP ==========")
    print(result)

    return result


# Sort values using argsort
def sort_values(arr):

    indexes = np.argsort(arr)

    print("\n========== NUMPY ARGSORT ==========")
    print("Sorted Indexes:", indexes)
    print("Sorted Values:", arr[indexes])

    return arr[indexes]


# Complete NumPy analysis
def perform_numpy_analysis(data, column="marks"):

    if data is None or column not in data.columns:
        print("Required data or column not available.")
        return

    arr = calculate_statistics(data, column)

    filter_values(arr)
    clip_values(arr)
    sort_values(arr)

    axis_analysis(data)

    print("\nNumPy analysis completed successfully!")
