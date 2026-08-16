import re
from rank_bm25 import BM25Okapi


class BM25Retriever:

    def __init__(self):
        self.documents = []
        self.tokenized_documents = []
        self.bm25 = None

    # ========================================================
    # TOKENIZATION
    # ========================================================

    def tokenize(self, text):

        if not text:
            return []

        text = text.lower()

        tokens = re.findall(
            r"\b\w+\b",
            text
        )

        return tokens

    # ========================================================
    # BUILD INDEX
    # ========================================================

    def build_index(self, chunks):

        self.documents = chunks

        self.tokenized_documents = [
            self.tokenize(
                chunk.get("text", "")
            )
            for chunk in chunks
        ]

        if not self.tokenized_documents:

            self.bm25 = None

            return

        self.bm25 = BM25Okapi(
            self.tokenized_documents
        )

    # ========================================================
    # SEARCH
    # ========================================================

    def search(
        self,
        query,
        top_k=10
    ):

        if self.bm25 is None:
            return []

        query_tokens = self.tokenize(query)

        if not query_tokens:
            return []

        scores = self.bm25.get_scores(
            query_tokens
        )

        ranked_indexes = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )

        results = []

        for index in ranked_indexes[:top_k]:

            result = dict(
                self.documents[index]
            )

            result["bm25_score"] = float(
                scores[index]
            )

            results.append(result)

        return results