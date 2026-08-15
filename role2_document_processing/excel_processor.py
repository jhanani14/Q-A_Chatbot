import pandas as pd
import re


def extract_numeric_value(value):
    """
    Extract a numeric value from text.

    Examples:
        '600 crore' -> 600.0
        '850 crore' -> 850.0
        '100' -> 100.0
        'Laptop' -> None
    """

    if pd.isna(value):
        return None

    value = str(value).strip()

    match = re.search(r"[-+]?\d+(?:\.\d+)?", value)

    if match:
        return float(match.group())

    return None


def process_excel(file_path):

    excel_file = pd.ExcelFile(file_path)

    documents = []

    for sheet_name in excel_file.sheet_names:

        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name
        )

       

        numeric_columns = [
            column
            for column in df.columns
            if pd.api.types.is_numeric_dtype(df[column])
        ]

       
        numeric_text_fields = {}

        for column in df.columns:

            if column in numeric_columns:
                continue

            extracted_values = df[column].apply(
                extract_numeric_value
            )

            valid_values = extracted_values.dropna()

            if len(valid_values) > 0:

                numeric_text_fields[column] = {
                    "min": float(valid_values.min()),
                    "max": float(valid_values.max()),
                    "average": float(valid_values.mean())
                }

       

        numeric_summary = {}

        for column in numeric_columns:

            values = pd.to_numeric(
                df[column],
                errors="coerce"
            ).dropna()

            if len(values) > 0:

                numeric_summary[column] = {
                    "min": float(values.min()),
                    "max": float(values.max()),
                    "average": float(values.mean())
                }

       

        for index, row in df.iterrows():

            content = " | ".join(
                f"{column}: {row[column]}"
                for column in df.columns
                if pd.notna(row[column])
            )

            # Extract numeric values from this row's text fields
            row_numeric_text_fields = {}

            for column in df.columns:

                if column in numeric_columns:
                    continue

                value = extract_numeric_value(row[column])

                if value is not None:
                    row_numeric_text_fields[column] = value

            document = {
                "content": content,
                "source": file_path,
                "type": "xlsx",
                "metadata": {
                    "sheet": sheet_name,
                    "row": index + 2,
                    "data_category": "structured",
                    "has_numeric_data": (
                        len(numeric_columns) > 0
                        or len(numeric_text_fields) > 0
                    ),
                    "numeric_columns": numeric_columns,
                    "numeric_summary": numeric_summary,
                    "numeric_text_fields": row_numeric_text_fields,
                    "numeric_text_summary": numeric_text_fields
                }
            }

            documents.append(document)

    return documents


if __name__ == "__main__":

    file_path = "data/financial_data.xlsx"

    documents = process_excel(file_path)

    for document in documents:
        print(document)