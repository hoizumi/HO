"""Text processing utilities."""

import re
import unicodedata
from collections import Counter


def word_count(text):
    """Return the number of words in text."""
    return len(text.split())


def char_count(text, include_spaces=True):
    """Return the number of characters in text."""
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))


def line_count(text):
    """Return the number of lines in text."""
    if not text:
        return 0
    return len(text.splitlines())


def most_common_words(text, n=10):
    """Return the n most common words in text as a list of (word, count) tuples."""
    words = re.findall(r"[a-z]+", text.lower())
    return Counter(words).most_common(n)


def slugify(text):
    """Convert text to a URL-friendly slug.

    Lowercases, normalizes unicode to ASCII, replaces runs of non-alphanumeric
    characters with a single hyphen, and strips leading/trailing hyphens.

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("  Héllo   Wörld  ")
    'hello-world'
    """
    # Normalize unicode characters to their closest ASCII equivalent
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    # Replace any run of non-alphanumeric characters with a single hyphen
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


# TODO: implement truncate(text, max_length, ellipsis="...") - truncate text
# to at most max_length characters. If truncated, append ellipsis. Truncate at
# the last word boundary so words are not split.
# Example: truncate("Hello world", 8) == "Hello..."
# Example: truncate("Hi", 10) == "Hi"


# TODO: implement wrap_text(text, width=80) - hard-wrap text at width columns,
# breaking at word boundaries. Return the wrapped string with newlines.
