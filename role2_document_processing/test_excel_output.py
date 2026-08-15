from excel_processor import process_excel


file_path = "data/financial_data.xlsx"


documents = process_excel(file_path)

print("Number of documents:", len(documents))

print("\nFirst document:")
print(documents[0])