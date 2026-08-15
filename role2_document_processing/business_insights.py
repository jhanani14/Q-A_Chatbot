import pandas as pd
import re


def extract_numeric_value(value):
    """
    Converts values such as:
    600 crore
    850 crore
    100
    into numeric values.
    """

    if pd.isna(value):
        return None

    value = str(value).strip()

    match = re.search(r"[-+]?\d+(?:\.\d+)?", value)

    if match:
        return float(match.group())

    return None


def generate_business_insights(file_path):

    excel_file = pd.ExcelFile(file_path)

    insights = []

    for sheet_name in excel_file.sheet_names:

        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name
        )

        if "Year" not in df.columns:
            continue

        # Convert Year to numeric
        df["Year"] = pd.to_numeric(
            df["Year"],
            errors="coerce"
        )

        df = df.dropna(subset=["Year"])

        if len(df) < 2:
            continue

        # Check every column except Year
        for column in df.columns:

            if column == "Year":
                continue

            numeric_values = df[column].apply(
                extract_numeric_value
            )

            valid_data = pd.DataFrame({
                "Year": df["Year"],
                "Value": numeric_values
            }).dropna()

            if len(valid_data) < 2:
                continue

            valid_data = valid_data.sort_values("Year")

            first_year = int(valid_data.iloc[0]["Year"])
            last_year = int(valid_data.iloc[-1]["Year"])

            first_value = valid_data.iloc[0]["Value"]
            last_value = valid_data.iloc[-1]["Value"]

            change = last_value - first_value

            if first_value != 0:
                percentage_change = (
                    change / first_value
                ) * 100
            else:
                percentage_change = 0

            direction = (
                "increased"
                if change > 0
                else "decreased"
                if change < 0
                else "remained unchanged"
            )

            insight = {
                "sheet": sheet_name,
                "column": column,
                "first_year": first_year,
                "last_year": last_year,
                "first_value": first_value,
                "last_value": last_value,
                "change": change,
                "percentage_change": percentage_change,
                "direction": direction
            }

            insights.append(insight)

    return insights


if __name__ == "__main__":

    file_path = "data/financial_data.xlsx"

    insights = generate_business_insights(file_path)

    print("========== BUSINESS INSIGHTS ==========")

    for insight in insights:

        print(
            f"\nSheet: {insight['sheet']}"
        )

        print(
            f"Column: {insight['column']}"
        )

        print(
            f"{insight['first_year']} → "
            f"{insight['last_year']}"
        )

        print(
            f"Value: {insight['first_value']} → "
            f"{insight['last_value']}"
        )

        print(
            f"Change: {insight['change']}"
        )

        print(
            f"Percentage change: "
            f"{insight['percentage_change']:.2f}%"
        )

        print(
            f"Trend: {insight['direction']}"
        )