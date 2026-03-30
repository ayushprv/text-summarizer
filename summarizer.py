import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from preprocessing import split_sentences, preprocess_sentences


def compute_tfidf_scores(sentences, processed_sentences):
    vectorizer = TfidfVectorizer(min_df=1)
    tfidf_matrix = vectorizer.fit_transform(processed_sentences)
    tfidf_array = tfidf_matrix.toarray()
    sentence_scores = np.sum(tfidf_array, axis=1)
    scored_sentences = list(zip(sentence_scores, sentences))
    return scored_sentences


def summarize(text, num_sentences=3):
    sentences = split_sentences(text)

    if len(sentences) == 0:
        return "Error: No sentences found in the input text."

    if num_sentences >= len(sentences):
        return text.strip()

    processed_sentences = preprocess_sentences(sentences)
    scored_sentences = compute_tfidf_scores(sentences, processed_sentences)

    top_sentences = sorted(scored_sentences, key=lambda x: x[0], reverse=True)[:num_sentences]

    top_original_sentences = []
    for sentence in sentences:
        for score, top_sent in top_sentences:
            if sentence == top_sent:
                top_original_sentences.append(sentence)
                break

    summary = ' '.join(top_original_sentences)
    return summary
