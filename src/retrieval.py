import csv
import re
import math
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "practice-data.csv"

STOPWORDS = {
    "how", "do", "i", "a", "an", "the", "is", "are", "can",
    "you", "me", "my", "to", "in", "of", "and", "or", "it",
    "this", "that", "use", "by"
}


def tokenize(text):
    """Convert text into lowercase searchable terms."""
    if not isinstance(text, str):
        return []
    words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())
    return [word for word in words if word not in STOPWORDS]


class RetrievalPipeline:
    def __init__(self, data_path=DATA_FILE):
        self.data_path = Path(data_path)
        self.documents = []
        self.index = []
        self.idf = {}
        self.load_documents()
        self.build_index()

    def load_documents(self):
        """Load supplied CSV records without changing their original fields."""
        with self.data_path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            required = {
                "document_id", "section", "text",
                "question", "expected_answer"
            }

            if not required.issubset(reader.fieldnames or []):
                raise ValueError("Dataset is missing required columns.")

            self.documents = list(reader)

    def build_index(self):
        """Create a searchable token index for each document."""
        self.index = []

        for document in self.documents:
            searchable_text = " ".join([
                document.get("section", ""),
                document.get("text", ""),
                document.get("question", ""),
                document.get("expected_answer", "")
            ])

            tokens = tokenize(searchable_text)
            self.index.append(Counter(tokens))

        total_docs = len(self.index)
        document_frequency = Counter()

        for token_counts in self.index:
            for term in token_counts:
                document_frequency[term] += 1

        self.idf = {
            term: math.log(1 + (total_docs - frequency + 0.5)
                           / (frequency + 0.5))
            for term, frequency in document_frequency.items()
        }

    def retrieve(self, query, top_k=3):
        """Rank documents using a lightweight BM25-style scoring method."""
        if not isinstance(query, str):
            raise TypeError("Query must be a string.")

        if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k < 1:
            raise ValueError("top_k must be a positive integer.")

        query_terms = tokenize(query)

        if not query_terms:
            return {
                "status": "abstain",
                "message": "Query is empty or contains no searchable terms.",
                "results": []
            }

        scores = []
        k1 = 1.5
        b = 0.75
        average_length = (
            sum(sum(index.values()) for index in self.index)
            / max(len(self.index), 1)
        )

        for position, term_counts in enumerate(self.index):
            document_length = sum(term_counts.values())
            score = 0.0

            for term in set(query_terms):
                frequency = term_counts.get(term, 0)

                if frequency == 0:
                    continue

                idf = self.idf.get(term, 0)
                denominator = frequency + k1 * (
                    1 - b + b * document_length / max(average_length, 1)
                )
                score += idf * (
                    frequency * (k1 + 1) / denominator
                )

            if score > 0:
                scores.append((score, position))

        scores.sort(key=lambda item: (-item[0], item[1]))

        results = []
        for score, position in scores[:top_k]:
            document = self.documents[position]
            results.append({
                "document_id": document["document_id"],
                "section": document["section"],
                "text": document["text"],
                "question": document["question"],
                "expected_answer": document["expected_answer"],
                "score": round(score, 4)
            })

        return {
            "status": "success" if results else "abstain",
            "message": "Relevant excerpts retrieved." if results
                       else "No relevant documents found.",
            "results": results
        }


if __name__ == "__main__":
    pipeline = RetrievalPipeline()
    query = input("Enter your question: ")
    output = pipeline.retrieve(query)

    print("\nRetrieval result:")
    print(f"Status: {output['status']}")
    print(f"Message: {output['message']}")

    for result in output["results"]:
        print(
            f"\n{result['document_id']} | {result['section']}"
            f"\nScore: {result['score']}"
            f"\nExcerpt: {result['text']}"
            f"\nExpected answer: {result['expected_answer']}"
        )
