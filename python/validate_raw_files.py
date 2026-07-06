import os
import pandas as pd


RAW_DATA_PATH = "data/raw"

REQUIRED_FILES = {
    "patients.csv": ["patient_id", "first_name", "last_name", "date_of_birth", "gender", "phone", "email", "registration_date"],
    "doctors.csv": ["doctor_id", "first_name", "last_name", "specialty", "phone", "email", "active_flag"],
    "appointments.csv": ["appointment_id", "patient_id", "doctor_id", "appointment_date", "appointment_status", "reason"],
    "lab_results.csv": ["lab_result_id", "patient_id", "test_name", "test_date", "result_value", "result_unit", "result_status"],
    "billing.csv": ["billing_id", "patient_id", "appointment_id", "billing_date", "amount", "insurance_provider", "payment_status"],
}

PRIMARY_KEYS = {
    "patients.csv": "patient_id",
    "doctors.csv": "doctor_id",
    "appointments.csv": "appointment_id",
    "lab_results.csv": "lab_result_id",
    "billing.csv": "billing_id",
}
def validate_file_exists(file_name):
    file_path = os.path.join(RAW_DATA_PATH, file_name)

    if not os.path.exists(file_path):
        print(f"❌ Missing file: {file_name}")
        return False

    print(f"✅ Found file: {file_name}")
    return True


def validate_columns(file_name, required_columns):
    file_path = os.path.join(RAW_DATA_PATH, file_name)
    df = pd.read_csv(file_path)

    actual_columns = list(df.columns)
    missing_columns = [col for col in required_columns if col not in actual_columns]

    if missing_columns:
        print(f"❌ {file_name} is missing columns: {missing_columns}")
        return False

    print(f"✅ {file_name} has all required columns")
    return True


def validate_empty_file(file_name):
    file_path = os.path.join(RAW_DATA_PATH, file_name)
    df = pd.read_csv(file_path)

    if df.empty:
        print(f"❌ {file_name} is empty")
        return False

    print(f"✅ {file_name} has {len(df)} rows")
    return True

def validate_duplicate_ids(file_name, id_column):
    file_path = os.path.join(RAW_DATA_PATH, file_name)
    df = pd.read_csv(file_path)

    if id_column not in df.columns:
        print(f"❌ Cannot check duplicates. Missing ID column: {id_column}")
        return False

    duplicate_count = df[id_column].duplicated().sum()

    if duplicate_count > 0:
        print(f"❌ {file_name} has {duplicate_count} duplicate {id_column} values")
        return False

    print(f"✅ {file_name} has no duplicate {id_column} values")
    return True

def validate_required_values(file_name, required_columns): 
    file_path = os.path.join(RAW_DATA_PATH, file_name)
    df = pd.read_csv(file_path)

    missing_values = df[required_columns].isnull().sum()
    print (missing_values)
    missing_values = missing_values[missing_values > 0]

    if not missing_values.empty:
        print(f"❌ {file_name} has missing values:")
        print(missing_values)
        return False

    print(f"✅ {file_name} has no missing values in required columns")
    return True    


def main():
    print("Starting raw file validation...\n")

    all_checks_passed = True

    for file_name, required_columns in REQUIRED_FILES.items():
        print(f"Validating {file_name}...")

        if not validate_file_exists(file_name):
            all_checks_passed = False
            continue

        if not validate_columns(file_name, required_columns):
            all_checks_passed = False

        if not validate_empty_file(file_name):
            all_checks_passed = False

        if not validate_duplicate_ids(file_name, PRIMARY_KEYS[file_name]):
            all_checks_passed = False

        if not validate_required_values(file_name, required_columns):
            all_checks_passed = False

        print("-" * 50)

    if all_checks_passed:
        print("\n✅ All raw file validation checks passed.")
    else:
        print("\n❌ Some validation checks failed.")


if __name__ == "__main__":
    main()