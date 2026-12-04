
# Python Collections Processing Module


# Store student records in a list of dictionaries
def store_records(records):
    student_records = records.to_dict("records")
    return student_records


# Store fixed values using tuples
def fixed_data():
    subjects = ("maths", "science", "english")
    grade_boundaries = (35, 50, 60, 70, 80, 90, 100)

    return subjects, grade_boundaries


# Find unique values using sets
def unique_values(records, key):
    values = set()

    for record in records:
        if key in record:
            values.add(record[key])

    return values


# Count frequency using dictionary
def count_frequency(items):
    frequency = {}

    for item in items:
        frequency[item] = frequency.get(item, 0) + 1

    return frequency


# Perform set operations
def set_operations(set1, set2):
    return {
        "intersection": set1.intersection(set2),
        "union": set1.union(set2),
        "difference": set1.difference(set2)
    }


# Sort records by a selected key
def sort_records(records, key, descending=False):
    return sorted(
        records,
        key=lambda x: (
            x.get(key) is None,
            x.get(key, 0)
        ),
        reverse=descending
    )


# Display collection information
def display_collections(records):

    print("\n========== PYTHON COLLECTIONS ==========")

    subjects, grades = fixed_data()

    print("\nSubjects Tuple:", subjects)
    print("Grade Boundaries Tuple:", grades)

    departments = unique_values(records, "department")
    cities = unique_values(records, "city")

    print("\nUnique Departments:", departments)
    print("Unique Cities:", cities)

    department_count = count_frequency(
        [record.get("department") for record in records]
    )

    print("\nDepartment Frequency:")
    print(department_count)

    print("\nCollections processing completed!")
