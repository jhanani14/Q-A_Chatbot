from app.retrieval.pipeline import RAGRetrievalPipeline


def main():

    pipeline = RAGRetrievalPipeline()

    query = "What was the company's revenue?"

    result = pipeline.run(
        query=query,
        top_k=3
    )

    print("\n====================")
    print("CONTEXT")
    print("====================")

    print(result["context"])

    print("\n====================")
    print("SOURCES")
    print("====================")

    for source in result["sources"]:
        print(source)


if __name__ == "__main__":
    main()