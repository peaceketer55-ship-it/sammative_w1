
"""Analyze word and sentence statistics in a news article."""

import re
from collections import Counter
from pathlib import Path


def count_specific_word(text, search_word):
    """Count occurrences of a specific word, ignoring case."""
    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())
    return words.count(search_word.lower())


def identify_most_common_word(text):
    """Return the most frequently occurring word."""
    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)
    return word_counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    """Calculate the average length of words, excluding punctuation."""
    words = re.findall(r"\b[a-zA-Z0-9]+\b", text)

    if not words:
        return 0

    total_length = sum(len(word) for word in words)
    return total_length / len(words)


def count_paragraphs(text):
    """Count paragraphs separated by empty lines."""
    paragraphs = re.split(r"\n\s*\n", text.strip())

    if not text.strip():
        return 1

    return len(paragraphs)


def count_sentences(text):
    """Count sentences using periods, exclamation marks, and question marks."""
    if not text.strip():
        return 1

    sentences = re.findall(r"[.!?]+", text)
    return len(sentences)


def main():
    """Read the article and display its text analysis."""
    article_path = Path("news_article.txt")

    try:
        with article_path.open("r", encoding="utf-8") as file:
            article_text = file.read()
    except FileNotFoundError:
        print("Error: news_article.txt was not found.")
        return

    search_word = input("Enter the word you want to count: ")

    print("\n--- News Article Analysis ---")
    print(f"Occurrences of '{search_word}': "
          f"{count_specific_word(article_text, search_word)}")
    print(f"Most common word: "
          f"{identify_most_common_word(article_text)}")
    print(f"Average word length: "
          f"{calculate_average_word_length(article_text):.2f}")
    print(f"Number of paragraphs: "
          f"{count_paragraphs(article_text)}")
    print(f"Number of sentences: "
          f"{count_sentences(article_text)}")


if __name__ == "__main__":
    main()
