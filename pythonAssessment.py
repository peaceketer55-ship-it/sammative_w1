
"""Analyze word and sentence statistics in a news article."""

import re
from collections import Counter
from pathlib import Path


def count_specific_word(text, search_word):
    """Count occurrences of a specific word, ignoring case."""
    if not search_word.strip():
        return 0

    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())
    count = 0

    for word in words:
        if word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    """Return the most frequently occurring word."""
    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

    if not words:
        return None
    else:
        word_counts = Counter(words)
        return word_counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    """Calculate the average length of words, excluding punctuation."""
    words = re.findall(r"\b[a-zA-Z0-9]+\b", text)

    if not words:
        return 0
    else:
        total_length = 0

        for word in words:
            total_length += len(word)

        return total_length / len(words)


def count_paragraphs(text):
    """Count paragraphs separated by empty lines."""
    if not text.strip():
        return 1

    lines = text.splitlines()
    paragraph_count = 0
    inside_paragraph = False
    index = 0

    while index < len(lines):
        if lines[index].strip():
            if not inside_paragraph:
                paragraph_count += 1
                inside_paragraph = True
        else:
            inside_paragraph = False

        index += 1

    return paragraph_count


def count_sentences(text):
    """Count sentences using periods, exclamation marks, and question marks."""
    if not text.strip():
        return 1

    sentence_count = 0
    index = 0

    while index < len(text):
        if text[index] in ".!?":
            if index == 0 or text[index - 1] not in ".!?":
                sentence_count += 1

        index += 1

    return sentence_count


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
    print(
        f"Occurrences of '{search_word}': "
        f"{count_specific_word(article_text, search_word)}"
    )
    print(f"Most common word: {identify_most_common_word(article_text)}")
    print(
        f"Average word length: "
        f"{calculate_average_word_length(article_text):.2f}"
    )
    print(f"Number of paragraphs: {count_paragraphs(article_text)}")
    print(f"Number of sentences: {count_sentences(article_text)}")


if __name__ == "__main__":
    main()
