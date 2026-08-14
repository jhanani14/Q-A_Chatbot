from app.retrieval.qdrant_store import QdrantStore


def main():

    store = QdrantStore()

    print()
    print("Qdrant initialized successfully.")

    print()
    print("Collection:")

    info = store.collection_info()

    print(info)


if __name__ == "__main__":
    main()