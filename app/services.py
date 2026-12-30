import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def find_relevant_sentence(text_chunk: str, query: str):

    sentences = re.split(r'(?<=[.!?])\s+', text_chunk.strip())

    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]

    if not sentences:
        return None, 0.0

    documents = sentences + [query]

    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
        scores = cosine_similarity(
            tfidf_matrix[-1],
            tfidf_matrix[:-1]
        ).flatten()

        best_index = scores.argmax()
        best_score = float(scores[best_index])

        return sentences[best_index], best_score

    except ValueError:
        return None, 0.0


def verify_result(score: float):
    return "Supported" if score >= 0.1 else "Not Supported"