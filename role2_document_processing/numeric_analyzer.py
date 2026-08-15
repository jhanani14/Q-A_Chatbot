import pandas as pd


def analyze_numeric_data(file_path):

    results = {}

    if file_path.endswith(".csv"):

        df = pd.read_csv(file_path)

        for column in df.columns:

            if pd.api.types.is_numeric_dtype(df[column]):

                results[column] = {
                    "count": int(df[column].count()),
                    "total": float(df[column].sum()),
                    "average": float(df[column].mean()),
                    "minimum": float(df[column].min()),
                    "maximum": float(df[column].max())
                }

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

                    results[sheet_name][column] = {
                        "count": int(df[column].count()),
                        "total": float(df[column].sum()),
                        "average": float(df[column].mean()),
                        "minimum": float(df[column].min()),
                        "maximum": float(df[column].max())
                    }

    else:

        raise ValueError(
            "Only CSV and XLSX files are supported."
        )

    return results


if __name__ == "__main__":

    file_path = "data/sales_data.csv"

    analysis = analyze_numeric_data(file_path)

    print("Numeric Data Analysis:")

    for column, values in analysis.items():

        print(f"\n{column}")

        if isinstance(values, dict) and "count" in values:

            for key, value in values.items():
                print(f"  {key}: {value}")

        else:

            for key, value in values.items():

                print(f"\n  {key}")

                for metric, result in value.items():
                    print(f"    {metric}: {result}")