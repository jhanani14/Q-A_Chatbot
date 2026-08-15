from .processor import process_document


def test_document(file_path, document_type):
    print(f"\n========== {document_type} INTEGRATION TEST ==========")
    print(f"Processing file: {file_path}")

    try:
        documents = process_document(file_path)

        print(f"{document_type} documents created: {len(documents)}")

        if documents:
            print(f"\nFirst {document_type} document:")
            print(documents[0])

    except Exception as error:
        print(f"\nERROR processing {document_type}:")
        print(error)


if __name__ == "__main__":

    # Your enhanced Excel processor
    test_document(
        "data/financial_data.xlsx",
        "XLSX"
    )

    # Your enhanced CSV processor
    test_document(
        "data/sales_data.csv",
        "CSV"
    )

    print("\n========================================")
    print("XLSX AND CSV INTEGRATION TEST COMPLETED")
    print("========================================")
    print("\n========== TXT INTEGRATION TEST ==========")

txt_file = "data/test.txt"

txt_documents = process_document(txt_file)

print(f"TXT documents created: {len(txt_documents)}")

if txt_documents:
    print("\nFirst TXT document:")
    print(txt_documents[0])
print("\n========== DOCX INTEGRATION TEST ==========")

docx_file = "data/test.docx"

docx_documents = process_document(docx_file)

print(f"DOCX documents created: {len(docx_documents)}")

if docx_documents:
    print("\nFirst DOCX document:")
    print(docx_documents[0])
print("\n========== PPTX INTEGRATION TEST ==========")

pptx_file = "data/test.pptx"

pptx_documents = process_document(pptx_file)

print(f"PPTX documents created: {len(pptx_documents)}")

if pptx_documents:
    print("\nFirst PPTX document:")
    print(pptx_documents[0])
print("\n========== PDF INTEGRATION TEST ==========")

pdf_file = "data/test.pdf"

pdf_documents = process_document(pdf_file)

print(f"PDF documents created: {len(pdf_documents)}")

if pdf_documents:
    print("\nFirst PDF document:")
    print(pdf_documents[0])