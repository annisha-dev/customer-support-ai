import re

# Basic stopwords list (without nltk)
basic_stopwords = {
    "the", "is", "in", "and", "to", "of", "for", "on", "with",
    "a", "an", "my", "it", "this", "that", "i", "am", "are",
    "was", "were", "be", "been", "being", "have", "has", "had",
    "do", "does", "did", "but", "if", "or", "because", "as",
    "until", "while", "at", "by", "about", "against", "between",
    "into", "through", "during", "before", "after", "above",
    "below", "from", "up", "down", "out", "over", "under",
    "again", "further", "then", "once"
}


def clean_text(text):
    # convert to string (safe)
    text = str(text)

    # lowercase
    text = text.lower()

    # remove special characters, numbers, punctuation
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # tokenize
    words = text.split()

    # remove stopwords
    filtered_words = [
        word for word in words
        if word not in basic_stopwords
    ]

    # join back into sentence
    cleaned_text = " ".join(filtered_words)

    return cleaned_text