import pandas as pd
import numpy as np
import json

import datetime

def load_json(conf_path):
    with open(conf_path, 'r') as file:
        data = json.load(file)
    return data

def readfile(file_path):
    df = pd.read_csv(file_path)
    print(df)
    return df

def exploredf(df):
    print('************* Data Frame Information **************')
    print(df.shape)
    df.info()
    print('************* Missing columns **************')
    missing_values_per_column = df.isnull().sum()
    columns_with_missing_values = missing_values_per_column[missing_values_per_column > 0]
    print(columns_with_missing_values)
    print(type(columns_with_missing_values))
    print('\n' * 2)
    return columns_with_missing_values


def analyse_for_categorization(df):
    col_headers = df.columns.to_list()
    cols_int = df.select_dtypes(include=np.number).columns.to_list()
    unique_values = []

    interim_df = pd.DataFrame(
    columns=[
        "Column",
        "Unique_Count",
        "Unique_Percentage"])
    analysis_uniqueness = {}

    for item in col_headers:
        print('****Unique values to identify outliers****')
        

        len_unique = len(df[item].unique())
        percent_unique = (len_unique / len(df)) * 100

        analysis_uniqueness[item] = {
            # "Column": item,
            "Unique_Count": len_unique, 
            "Unique_Percentage": percent_unique
        }       


    interim_df = pd.DataFrame(analysis_uniqueness).T.reset_index().rename(columns={"index": "Column"})
    print("interim_df", interim_df)

    return interim_df


def dq_check_dup(df, field):
    print('************* Duplicate records **************')

    duplicate_records=df.loc[df[field].duplicated(keep=False)]
    # Sort duplicate records based on the specified field
    duplicate_records = duplicate_records.sort_values(by=field)
    
    print(duplicate_records)
    print('\n' * 2)

def dq_handle_dup(df, field):
    total_duplicates_rows = df.duplicated().sum()
    count_duplicate_empid_only = df[field].duplicated().sum()

    print(total_duplicates_rows)
    print(count_duplicate_empid_only)

    if total_duplicates_rows > 0:
       print("Before dropping duplicates")
       print(df.shape)
       df = df.drop_duplicates()
    
    print("After dropping duplicates")
    print(df.shape)
    print(df[field].duplicated().sum())
    return df
    
    
def analyse_missing_value(df, missing_col_series):
    print("************** Missing Value Handling ***********")

    missing_cols = missing_col_series.index.tolist()
    working_df = pd.DataFrame(
    columns=[
        "Column",
        "Missing_Count",
        "Data_Type",
        "Missing_Percentage"])
    analysis_record = {}
    for col in missing_cols:
        missing_count = missing_col_series[col]

        missing_percentage = round((missing_count/len(df)) * 100, 2)
  
        analysis_record[col] = {
            "Missing_Count": missing_count,
            "Data_Type": df[col].dtype,
            "Missing_Percentage": missing_percentage,
            "Suggested Strategy": "Pending"
        }

    working_df = pd.DataFrame(analysis_record).T.reset_index().rename(columns={"index": "Column"})
    print("Summary of Missing Values:")
    print(working_df)
    recommend_imputation_strategy(df, working_df)
    return working_df

def recommend_imputation_strategy(df, working_df):
    print("************** Suggest Missing Value Handling Strategy ***********")
    print("Summary of Missing Values with Suggested Strategies:")
    #iterrows() is used to iterate over DataFrame rows as (index, Series) pairs.
    identifier_patterns = ["_id", "id", "id_", "code", "number", "num", "key"]
    numeric_string_cols = []
    for index, row in working_df.iterrows():
        col = row['Column']
        col = col.lower()
        missing_percentage = row['Missing_Percentage']
        data_type = row['Data_Type']

        if col.endswith(tuple(identifier_patterns)) or col.startswith(tuple(identifier_patterns)):
            strategy = "Drop Column"
        elif missing_percentage > 50:
            strategy = "Manual review needed to drop column"
        elif data_type == 'object':
            strategy = "Check for mode or frequent value to fill"
        elif pd.api.types.is_string_dtype(df[col]):
            numeric_string_cols = detect_numeric_strings(df, col, numeric_string_cols)
            if col in numeric_string_cols:
                strategy = "Convert to numeric and fill with Mean/Median"
            else:
                strategy = "Check for mode or frequent value to fill"
        elif pd.api.types.is_numeric_dtype(df[col]):
            skewness = df[col].skew()
            if skewness >= -0.5 and skewness <= 0.5:
                strategy = "Fill with Mean"
            else:
                strategy = "Fill with Median"
        else:
            strategy = "Custom Strategy Needed"

        working_df.at[index, 'Suggested Strategy'] = strategy 
    return working_df
    

def detect_numeric_strings(df, col, numeric_string_cols):
    print("************** Numeric String Detection ***********")
    numeric_strings = df[df[col].str.contains(r'^-?\d+\.?\d*$', na=False)]
    if not numeric_strings.empty:
        print(f"Found numeric strings in column '{col}':")
        numeric_string_cols.append(col)
    return numeric_string_cols

def analyze_numeric_format(df):

    numeric_format_results = {}
    for col in df.columns:
        # if df[col].dtype == 'object':
        if pd.api.types.is_string_dtype(df[col]):
            temporary_col = df[col].astype("string").copy()
            is_numeric_column = True
            valid_value_count = 0
            for value in temporary_col:
                if pd.isna(value):
                   continue

                valid_value_count += 1
                value = value.strip()
                
                value = value.replace(',', '')  # Remove commas from the string
                value = value.replace('$', '')  # Remove dollar signs from the string
                try:
                    numeric_value = float(value)
                    if not np.isfinite(numeric_value):
                        is_numeric_column = False
                        break

                except ValueError:
                   is_numeric_column = False
                   break
            if valid_value_count == 0:
               numeric_format_results[col] = "Manual Review"
            else:
                numeric_format_results[col] = (
                    "Numeric" if is_numeric_column else "Non-Numeric"
                                        )

    return numeric_format_results


def apply_missing_value_strategies(df, strategy_df):
    print("************** Data Cleaning ***********")
    cleaned_df = df.copy()
    
    for index, row in strategy_df.iterrows():
        col = row['Column']
        strategy = row['Suggested Strategy']

        if strategy == "Drop Column":
            cleaned_df.drop(columns=[col], inplace=True)
            print(f"Dropped column: {col}")
        elif strategy == "Manual review needed to drop column":
            print(f"Manual review needed for column: {col}")
            user_input = input(f"Do you want to drop the column '{col}'? (yes/no): ").strip().lower()
            if user_input == "yes":
                cleaned_df.drop(columns=[col], inplace=True)
                print(f"Dropped column: {col}")
        elif strategy == "Check for mode or frequent value to fill":
            mode_value = cleaned_df[col].mode()[0]
            cleaned_df[col] = cleaned_df[col].fillna(mode_value)
            print(f"Filled missing values in column '{col}' with mode: {mode_value}")
        elif strategy == "Convert to numeric and fill with Mean/Median":
            cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
            mean_value = cleaned_df[col].mean()
            median_value = cleaned_df[col].median()
            if abs(mean_value - median_value) < 1e-5:
                # cleaned_df[col].fillna(mean_value, inplace=True)
                cleaned_df[col] = cleaned_df[col].fillna(mean_value)
                print(f"Filled missing values in column '{col}' with mean: {mean_value}")
            else:
                # cleaned_df[col].fillna(median_value, inplace=True)
                cleaned_df[col] = cleaned_df[col].fillna(median_value)
                print(f"Filled missing values in column '{col}' with median: {median_value}")
        elif strategy == "Fill with Mean":
            mean_value = cleaned_df[col].mean()
            cleaned_df[col] = cleaned_df[col].fillna(mean_value)
            print(f"Filled missing values in column '{col}' with mean: {mean_value}")
        elif strategy == "Fill with Median":
            median_value = cleaned_df[col].median()
            cleaned_df[col] = cleaned_df[col].fillna(median_value)
            print(f"Filled missing values in column '{col}' with median: {median_value}")
        else:
            print(f"No specific cleaning strategy for column: {col}")
    return cleaned_df



def standardize_data(df):
    print("************** Data Standardization ***********")
    std_txt_df = standardize_text(df)
    std_cat_df= standardize_categories(std_txt_df)
    std_dt_df = standardize_dates(std_cat_df)
    final_df = standardize_numeric_formats(std_dt_df)
    print("FINAL DF", final_df)
    return final_df

def standardize_text(df):
    if df.dtypes.apply(lambda x: x == 'string').any():
        text_cols = df.select_dtypes(include='string').columns
        for col in text_cols:
            df[col] = df[col].str.strip().str.lower()
            print(f"Standardized text in column: {col}")
    return df

def standardize_categories(df):
    unique_df = analyse_for_categorization(df)
    print("Unique values for categorization analysis:")
    conf_path = r'C:\\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\config\\category_mappings.json'
    config_data = load_json(conf_path)
    dataset_identifiers = {
        "employee": "employee_id",
        "order": "order_id",
        "student": "student_id",
        "weather": "reading_id"
    }
    dataset_name = next(
        (name for name, identifier in dataset_identifiers.items() if identifier in df.columns),
        ""
    )

    if not dataset_name:
        print("Dataset name could not be determined based on the columns.")
        return df
    dataset_mappings = config_data.get(dataset_name, {})
    
    categorical_cols = unique_df.loc[unique_df['Unique_Count'] < 15, 'Column'].tolist()

    for col in categorical_cols:    
        # Skip numeric columns and identifiers
        if pd.api.types.is_numeric_dtype(df[col]):
            print(f"Skipping numeric column: {col}")
            continue
        if col.lower().endswith("_id"):
            continue
        print(f"\nBefore standardization: {col}")
        print(df[col].unique())

        df[col] = (
            df[col]
            .astype('string')
            .str.strip()
            .str.lower()
        )

        mapping = dataset_mappings.get(col, {})
        if mapping:
            df[col] = df[col].replace(mapping)

        # Convert to categorical dtype
        df[col] = df[col].astype('category')

        print(f"After standardization: {col}")
        print(df[col].unique())

    return df

def standardize_dates(df):
    date_cols = detect_date_columns(df)
    # test_df, summary_invalid_dates = test_validate_date_column()
    summary_invalid_dates = validate_date_column(df, date_cols)
    date_corrected_df = standardize_date_column(df, summary_invalid_dates)
    return date_corrected_df
    # standardize_date_column(test_df, summary_invalid_dates)


def detect_date_columns(df):
    print("************** Detect Date Columns ***********")
    date_formats = ['%Y-%m-%d', '%d/%m/%Y', '%m/%d/%Y', '%Y/%m/%d', '%d-%m-%Y', '%m-%d-%Y']
    date_patterns = ["date", "time", "timestamp", "dob"]
    date_cols = []
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            date_cols.append(col)
        elif pd.api.types.is_string_dtype(df[col]):
            
            col_lower = col.lower()
            if any(pattern in col_lower for pattern in date_patterns):
                date_cols.append(col)
            elif df[col].apply(lambda x: isinstance(x, str) and any(fmt in x for fmt in ['-', '/', ':'])).any():
                date_cols.append(col)

    return date_cols
            
    

def validate_date_column(df, date_cols):
    print(f"************** Validate Date Column  ***********")
    validation_results = []
    for col in date_cols:
        print(f"Validating date column: {col}")
        invalid_dates = []
        for date_str in df[col].dropna().unique():
            print(f"Validating date string: {date_str}")
            print(df[col].dtype)
            print(df[col].head(10))
            print(type(date_str), repr(date_str))
            if isinstance(date_str, str):
                try:
                    parsed_date = pd.to_datetime(date_str, errors='raise', format = 'mixed')
                except Exception as e:
                    print(f"Error parsing date '{date_str}' in column '{col}': {e}")
                    invalid_dates.append(date_str)
        if invalid_dates:
            print(f"Invalid dates found in column '{col}': {invalid_dates}")
        else:
            print(f"All dates in column '{col}' are valid.")

        percent_invalid = (len(invalid_dates) / len(df[col].dropna())) * 100 if len(df[col].dropna()) > 0 else 0
        print(f"Percentage of invalid dates in column '{col}': {percent_invalid:.2f}%")
        # summary_invalid_dates = pd.DataFrame({
        #     "Column": [col],
        #     "Invalid_Count": [len(invalid_dates)],
        #     "Total_Valid_Count": [len(df[col].dropna())],
        #     "Invalid_Percentage": [percent_invalid]
        # })
        validation_results.append({
            "Column": col,
            "Invalid_Count": len(invalid_dates),
            "Total_Valid_Count": len(df[col].dropna()),
            "Invalid_Percentage": percent_invalid
        })
    summary_invalid_dates = pd.DataFrame(validation_results)
    return summary_invalid_dates

    


# def test_validate_date_column():

#     test_df = pd.DataFrame({
#         "release_date": [
#             "2024-03-04",    # Valid ISO date
#             "15 feb 2024",   # Valid date
#             "03 nov 2025",   # Valid date
#             "2025-02-30",    # Invalid: February 30
#             "2025-13-01",    # Invalid: Month 13
#             "not_a_date",    # Invalid text
#             None,            # Missing date
#             "2024-02-29",    # Valid leap-year date
#             "2023-02-29",    # Invalid: Not a leap year
#             "03/04/2025"     # Ambiguous date
#         ]
#     })

#     date_cols = ["release_date"]

#     print("******** DATE VALIDATION TEST ********")

#     summary_invalid_dates  = validate_date_column(test_df, date_cols)
#     return test_df, summary_invalid_dates

def standardize_date_column(df, summary_invalid_dates):
    print(f"************** Standardize Date Column  ***********")
    if summary_invalid_dates.empty:
        print("No invalid dates to standardize.")
        return df
    else:
        for index, row in summary_invalid_dates.iterrows():
            col = row['Column']
            print(f"Standardizing date column: {col}")
            # df[col] = pd.to_datetime(df[col], errors='coerce', infer_datetime_format=True)
            df[col] = pd.to_datetime(df[col], errors='coerce', format='mixed')
            print(f"After standardization, column '{col}' has been converted to datetime format.")
            #print(df[col].head(10))
    return df            
    



def standardize_numeric_formats(df):
    numeric_format_results = analyze_numeric_format(df)
    print(numeric_format_results)
    if not numeric_format_results:
        print("No numeric string columns detected.")
        return df
    else:
        for col, result in numeric_format_results.items():
            if result == "Numeric":
                print(f"Standardizing numeric format for column: {col}")
                df[col] = pd.to_numeric(df[col].str.replace(',', '').str.replace('$', ''), errors='coerce')
                print(f"After standardization, column '{col}' has been converted to numeric format.")
            elif result == "Manual Review":
                print(f"Column '{col}' requires manual review for numeric format standardization.")
            else:
                print(f"Column '{col}' is non-numeric and will not be standardized.")
    return df


def validate_cleaned_data(original_df, cleaned_df, id_column=None):

    print("\n" + "*" * 60)
    print("FINAL DATA QUALITY VALIDATION")
    print("*" * 60)

    validation_passed = True

    # 1. Check whether DataFrame is empty
    if cleaned_df.empty:
        print("FAIL: Cleaned DataFrame is empty.")
        validation_passed = False
    else:
        print("PASS: Cleaned DataFrame contains records.")

    # 2. Check exact duplicates
    duplicate_count = cleaned_df.duplicated().sum()

    if duplicate_count > 0:
        print(f"FAIL: {duplicate_count} exact duplicate records remain.")
        validation_passed = False
    else:
        print("PASS: No exact duplicate records.")

    # 3. Check duplicate identifiers
    if id_column and id_column in cleaned_df.columns:

        duplicate_ids = cleaned_df[id_column].duplicated().sum()

        if duplicate_ids > 0:
            print(f"WARNING: {duplicate_ids} duplicate IDs remain.")
        else:
            print("PASS: No duplicate identifiers.")

    # 4. Check missing values
    missing_values = cleaned_df.isna().sum()
    remaining_missing = missing_values[missing_values > 0]

    if not remaining_missing.empty:
        print("\nWARNING: Missing values remain:")
        print(remaining_missing)
    else:
        print("PASS: No missing values.")

    # 5. Check numerical values
    numeric_cols = cleaned_df.select_dtypes(
        include=np.number
    ).columns

    for col in numeric_cols:

        invalid_numeric = (
            ~np.isfinite(cleaned_df[col].dropna().to_numpy(dtype=float))
        ).sum()

        if invalid_numeric > 0:
            print(
                f"FAIL: Column '{col}' contains "
                f"{invalid_numeric} non-finite numerical values."
            )
            validation_passed = False

    # 6. Check unexpected column removal
    removed_columns = set(original_df.columns) - set(cleaned_df.columns)

    if removed_columns:
        print("\nWARNING: Columns removed during cleaning:")
        print(removed_columns)
    else:
        print("PASS: No columns removed.")

    # 7. Compare record counts
    original_rows = len(original_df)
    cleaned_rows = len(cleaned_df)

    print(f"\nOriginal records: {original_rows}")
    print(f"Cleaned records: {cleaned_rows}")
    print(f"Records removed: {original_rows - cleaned_rows}")

    # 8. Check remaining whitespace
    text_cols = cleaned_df.select_dtypes(
        include=["object", "string"]
    ).columns

    for col in text_cols:

        values = cleaned_df[col].dropna()

        if not values.empty and values.map(
            lambda x: isinstance(x, str) and x != x.strip()
        ).any():
            print(f"WARNING: Extra whitespace remains in '{col}'.")

    # 9. Final result
    print("\n" + "*" * 60)

    if validation_passed:
        print("FINAL VALIDATION: PASSED")
    else:
        print("FINAL VALIDATION: FAILED")

    print("*" * 60)


    return validation_passed


# def export_csv(df):
#     print("************** Export CSV ***********")
#     df.to_csv("cleaned_data.csv", index=False)

def emp_data_cleanup():

    employee_df = readfile('C:\\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\data\\employees_messy.csv')
    exploredf(employee_df)
    dq_check_dup(employee_df, 'employee_id')
    duplicate_removed_df = dq_handle_dup(employee_df, 'employee_id')
    standardized_df = standardize_data(duplicate_removed_df)
    missing_col_series = exploredf(standardized_df)
    strategy_df = analyse_missing_value( standardized_df, missing_col_series)
    cleaned_df = apply_missing_value_strategies( standardized_df, strategy_df)
    final_check = validate_cleaned_data( employee_df, cleaned_df, 'employee_id')
    if final_check:
        print("Data cleaning and validation completed successfully.")
        cleaned_df.to_csv(r"C:\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\output\\cleaned_employee_data.csv", index=False)


def order_data_cleanup():

    orders_df = readfile('C:\\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\data\\orders_messy.csv')
    exploredf(orders_df)
    dq_check_dup(orders_df, 'order_id')
    duplicate_removed_df = dq_handle_dup(orders_df, 'order_id')
    standardized_df = standardize_data(duplicate_removed_df)
    missing_col_series = exploredf(standardized_df)
    strategy_df = analyse_missing_value( standardized_df, missing_col_series)
    cleaned_df = apply_missing_value_strategies( standardized_df, strategy_df)
    final_check = validate_cleaned_data( orders_df, cleaned_df, 'order_id')
    if final_check:
        print("Data cleaning and validation completed successfully.")
        cleaned_df.to_csv(r"C:\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\output\\cleaned_orders_data.csv", index=False)

def student_data_cleanup():
    students_df = readfile('C:\\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\data\\students_messy.csv')
    exploredf(students_df)
    dq_check_dup(students_df, 'student_id')
    duplicate_removed_df = dq_handle_dup(students_df, 'student_id')
    standardized_df = standardize_data(duplicate_removed_df)
    missing_col_series = exploredf(standardized_df)
    strategy_df = analyse_missing_value( standardized_df, missing_col_series)
    cleaned_df = apply_missing_value_strategies( standardized_df, strategy_df)
    final_check = validate_cleaned_data( students_df, cleaned_df, 'student_id')
    if final_check:
        print("Data cleaning and validation completed successfully.")
        cleaned_df.to_csv(r"C:\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\output\\cleaned_students_data.csv", index=False)



def weather_data_cleanup():

    weather_df = readfile('C:\\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\data\\weather_messy.csv')
    exploredf(weather_df)
    dq_check_dup(weather_df, 'reading_id')
    duplicate_removed_df = dq_handle_dup(weather_df, 'reading_id')
    standardized_df = standardize_data(duplicate_removed_df)
    missing_col_series = exploredf(standardized_df)
    strategy_df = analyse_missing_value( standardized_df, missing_col_series)
    cleaned_df = apply_missing_value_strategies( standardized_df, strategy_df)
    final_check = validate_cleaned_data( weather_df, cleaned_df, 'reading_id')
    if final_check:
        print("Data cleaning and validation completed successfully.")
        cleaned_df.to_csv(r"C:\Users\\senth\\Documents\\ai-engineering\\.vscode\\TutorLedLearning\\output\\cleaned_weather_data.csv", index=False)

def main():
    dataset = input("Enter dataset (employee/order/student/weather): ").strip().lower()

    match dataset:
        case "employee":
              emp_data_cleanup()
        case "order":
              order_data_cleanup()
        case "student":
              student_data_cleanup()
        case "weather":
              weather_data_cleanup()
        case _:
            print(f"Invalid dataset: {dataset}")
            print("Available options: employee, order, student, weather")

main()
