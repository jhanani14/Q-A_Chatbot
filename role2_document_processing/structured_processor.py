import os

from excel_processor import process_excel
from csv_processor import process_csv
from validator import validate_numeric_data
from data_type_detector import detect_data_types
from numeric_analyzer import analyze_numeric_data
from business_insights import generate_business_insights


def process_structured_file(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    print(f"\nProcessing file: {file_path}")



    print("\n--- DATA TYPE DETECTION ---")

    detect_data_types(file_path)

    

    print("\n--- DATA VALIDATION ---")

    validation_result = validate_numeric_data(file_path)

    if validation_result:
        print("Validation issues found:")

        for issue in validation_result:
            print(f"- {issue}")

        print("Continuing with available data...")

    else:
        print("Validation successful.")

   
    print("\n--- NUMERIC ANALYSIS ---")

    analyze_numeric_data(file_path)


    if extension == ".xlsx":

        print("\n--- BUSINESS INSIGHTS ---")

        insights = generate_business_insights(file_path)

        if insights:

            for insight in insights:

                print(
                    f"{insight['column']}: "
                    f"{insight['first_value']} → "
                    f"{insight['last_value']} | "
                    f"Change: {insight['change']} | "
                    f"Percentage: "
                    f"{insight['percentage_change']:.2f}% | "
                    f"Trend: {insight['direction']}"
                )

        else:

            print("No business insights available.")

 

    print("\n--- DOCUMENT PROCESSING ---")

    if extension == ".xlsx":

        documents = process_excel(file_path)

    elif extension == ".csv":

        documents = process_csv(file_path)

    else:

        print("Unsupported file type.")
        return []

    print(
        f"Processing completed. "
        f"Documents created: {len(documents)}"
    )

    if documents:

        print("\nFirst document:")
        print(documents[0])

    return documents


if __name__ == "__main__":

    
    print("\n========== EXCEL ==========")

    excel_file = "data/financial_data.xlsx"

    process_structured_file(excel_file)


    print("\n========== CSV ==========")

    csv_file = "data/sales_data.csv"

    process_structured_file(csv_file)