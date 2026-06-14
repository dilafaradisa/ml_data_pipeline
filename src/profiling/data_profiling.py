import pandas as pd
from datetime import datetime
import json


def check_missing_values(df):
    missing_values = {}

    for col in df.columns:
        missing_values[col] = df[col].isnull().sum()

    return missing_values


# def check_unique_values(df):
    # unique_values = {}

    # for col in df.columns:

    #     unique_count = df[col].nunique()

    #     unique_data = df[col].drop_duplicates()

    #     sample_values = []

    #     for value in unique_data[:3]:
    #         sample_values.append(value)

    #     unique_values[col] = {
    #         "unique_count": int(unique_count),
    #         "sample": sample_values
    #     }

    # return unique_values


def generate_profiling_report(dataframes):

    print("=" * 50)
    print("Generating Profiling Report...")
    print("=" * 50)

    column_info = {}
    data_size = {}
    data_types = {}
    missing_values = {}
    unique_values = {}

    for table_name, df in dataframes.items():

        column_info[table_name] = {
            "count": len(df.columns),
            "columns": list(df.columns)
        }

        data_size[table_name] = len(df)

        data_types[table_name] = {}

        for col in df.columns:
            data_types[table_name][col] = str(df[col].dtype)

        missing_values[table_name] = check_missing_values(df)

        unique_values[table_name] = check_unique_values(df)

    report = {
        "person_in_charge": "disa",
        "checking_date": datetime.now().strftime("%d/%m/%Y"),
        "column_info": column_info,
        "data_size": data_size,
        "data_type": data_types,
        "missing_value": missing_values
        # "unique_value": unique_values
    }

    

    with open(f'data_profiling.json', 'w') as file:
        file.write(json.dumps(report, indent= 4, default=str))

    print("=" * 50)
    print("Finished generating Profiling Report...")
    print("=" * 50)

    # return report