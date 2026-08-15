from pathlib import Path
import pandas as pd


# ============================================================
# GENERAL FILE VALIDATION
# ============================================================

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".pptx",
    ".xlsx",
    ".csv",
    ".txt",
}


def validate_file(file_path):
    """
    Validate an uploaded document before processing.

    Checks:
    1. File exists
    2. Path is a file
    3. File extension is supported

    No artificial file-size limit is applied.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File does not exist: {file_path}"
        )

    if not file_path.is_file():
        raise ValueError(
            f"Path is not a file: {file_path}"
        )

    extension = file_path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        supported = ", ".join(
            sorted(SUPPORTED_EXTENSIONS)
        )

        raise ValueError(
            f"Unsupported file type: {extension}. "
            f"Supported types: {supported}"
        )

    return True


# ============================================================
# NUMERIC / STRUCTURED DATA VALIDATION
# ============================================================

def validate_numeric_data(file_path):
    """
    Validate Excel and CSV files for missing values.

    Returns:
        List of validation errors.
        Empty list means no missing values were found.
    """

    errors = []

    file_path = str(file_path)

    # ---------------- CSV ----------------
    if file_path.lower().endswith(".csv"):

        df = pd.read_csv(file_path)

        for column in df.columns:

            missing_count = df[column].isna().sum()

            if missing_count > 0:
                errors.append(
                    f"{column} has {missing_count} missing value(s)"
                )

    # ---------------- EXCEL ----------------
    elif file_path.lower().endswith(".xlsx"):

        excel_file = pd.ExcelFile(file_path)

        for sheet_name in excel_file.sheet_names:

            df = pd.read_excel(
                file_path,
                sheet_name=sheet_name
            )

            for column in df.columns:

                missing_count = df[column].isna().sum()

                if missing_count > 0:
                    errors.append(
                        f"{sheet_name}: {column} "
                        f"has {missing_count} missing value(s)"
                    )

    else:
        errors.append("Unsupported file format")

    return errors


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    file_path = "data/sales_data.csv"

    print("========== FILE VALIDATION ==========")

    try:
        validate_file(file_path)
        print("File validation successful.")

    except Exception as error:
        print("File validation failed:")
        print(error)

    print("\n========== DATA VALIDATION ==========")

    errors = validate_numeric_data(file_path)

    if errors:

        print("Validation issues found:")

        for error in errors:
            print("-", error)

    else:

        print(
            "Validation successful: "
            "No missing values found."
        )