import pandas as pd


def detect_data_types(file_path):

    results = {}

    if file_path.endswith(".csv"):

        df = pd.read_csv(file_path)

        for column in df.columns:

            if pd.api.types.is_numeric_dtype(df[column]):
                results[column] = "numeric"

            elif pd.api.types.is_datetime64_any_dtype(df[column]):
                results[column] = "date"

            else:
                results[column] = "text"

    elif file_path.endswith(".xlsx"):

        excel_file = pd.ExcelFile(file_path)

        for sheet_name in excel_file.sheet_names:

            df = pd.read_excel(
                file_path,
                sheet_name=sheet_name
            )

            results[sheet_name] = {}

            for column in df.columns:

                if pd.api.types.is_numeric_dtype(df[column]):
                    results[sheet_name][column] = "numeric"

                elif pd.api.types.is_datetime64_any_dtype(df[column]):
                    results[sheet_name][column] = "date"

                else:
                    results[sheet_name][column] = "text"

    else:
        raise ValueError(
            "Only CSV and XLSX files are supported."
        )

    return results


if __name__ == "__main__":

    file_path = "data/sales_data.csv"

    data_types = detect_data_types(file_path)

    print("Detected data types:")

    for column, data_type in data_types.items():
        print(f"{column}: {data_type}")