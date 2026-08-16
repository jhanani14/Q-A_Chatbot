from rank_bm25 import BM25Okapi


class BM25Retriever:
    """
    Sparse / keyword-based retrieval using BM25.

    This retriever works on the text chunks that are already
    available in the application.
    """

    def __init__(self, chunks=None):

        self.chunks = chunks or []

        self.tokenized_corpus = [
            self._tokenize(chunk.get("text", ""))
            for chunk in self.chunks
        ]

        if self.tokenized_corpus:
            self.bm25 = BM25Okapi(self.tokenized_corpus)
        else:
            self.bm25 = None

    def _tokenize(self, text):

        return text.lower().split()

    def retrieve(self, query, top_k=5):

        if not self.bm25 or not self.chunks:
            return []

        query_tokens = self._tokenize(query)

        scores = self.bm25.get_scores(query_tokens)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )[:top_k]

        results = []

        for index in ranked_indices:

            chunk = self.chunks[index].copy()

            chunk["bm25_score"] = float(scores[index])

            results.append(chunk)

        return results