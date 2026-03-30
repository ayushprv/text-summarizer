import re


STOPWORDS = {
    'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
    'of', 'with', 'by', 'from', 'is', 'was', 'are', 'were', 'be', 'been',
    'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
    'could', 'should', 'may', 'might', 'shall', 'can', 'not', 'no', 'nor',
    'so', 'yet', 'both', 'either', 'neither', 'as', 'if', 'then', 'than',
    'that', 'this', 'these', 'those', 'it', 'its', 'i', 'me', 'my', 'we',
    'our', 'you', 'your', 'he', 'she', 'his', 'her', 'they', 'their',
    'what', 'which', 'who', 'whom', 'when', 'where', 'why', 'how', 'all',
    'each', 'every', 'any', 'more', 'most', 'other', 'into', 'about',
    'also', 'just', 'because', 'while', 'although', 'however', 'such',
    'there', 'one', 'two', 'up', 'out', 'over', 'under',
}


def split_sentences(text):
    text = text.strip()

    try:
        import nltk
        try:
            from nltk.tokenize import sent_tokenize
            sentences = sent_tokenize(text)
            sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
            if sentences:
                return sentences
        except Exception:
            pass
    except ImportError:
        pass

    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
    return sentences


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def tokenize(text):
    return text.split()


def remove_stopwords(tokens):
    return [word for word in tokens if word not in STOPWORDS]


def preprocess_sentences(sentences):
    processed = []
    for sentence in sentences:
        cleaned = clean_text(sentence)
        tokens = tokenize(cleaned)
        filtered = remove_stopwords(tokens)
        rejoined = ' '.join(filtered)
        processed.append(rejoined)
    return processed
