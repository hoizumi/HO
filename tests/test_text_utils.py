import pytest
from text_utils import word_count, char_count, line_count, most_common_words, slugify


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("one") == 1
    assert word_count("") == 0


def test_char_count():
    assert char_count("hello") == 5
    assert char_count("hello world", include_spaces=False) == 10
    assert char_count("hello world", include_spaces=True) == 11


def test_line_count():
    assert line_count("one\ntwo\nthree") == 3
    assert line_count("single") == 1
    assert line_count("") == 0


def test_most_common_words():
    result = most_common_words("the cat sat on the mat the", n=2)
    assert result[0] == ("the", 3)
    assert len(result) == 2


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_unicode():
    assert slugify("Héllo Wörld") == "hello-world"


def test_slugify_extra_spaces():
    assert slugify("  multiple   spaces  ") == "multiple-spaces"


def test_slugify_numbers():
    assert slugify("Python 3.11 release") == "python-3-11-release"


def test_slugify_already_slug():
    assert slugify("already-a-slug") == "already-a-slug"


def test_slugify_empty():
    assert slugify("") == ""


def test_slugify_only_special_chars():
    assert slugify("!@#$%") == ""
