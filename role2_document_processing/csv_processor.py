import pandas as pd


def process_csv(file_path):

    df = pd.read_csv(file_path)

    documents = []

    # Detect numeric columns
    numeric_columns = [
        column
        for column in df.columns
        if pd.api.types.is_numeric_dtype(df[column])
    ]

    for index, row in df.iterrows():

        content = " | ".join(
            f"{column}: {row[column]}"
            for column in df.columns
            if pd.notna(row[column])
        )

        document = {
            "content": content,
            "source": file_path,
            "type": "csv",
            "metadata": {
                "row": index + 2,
                "data_category": "structured",
                "has_numeric_data": len(numeric_columns) > 0,
                "numeric_columns": numeric_columns
            }
        }

        documents.append(document)

    return documents


if __name__ == "__main__":

    file_path = "data/sales_data.csv"

    documents = process_csv(file_path)

    for document in documents:
        print(document)