# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A minimal Python text processing utility library. Single module (`text_utils.py`) with no external dependencies — stdlib only (`re`, `unicodedata`, `collections`).

## Commands

```bash
# Run all tests
pytest

# Run a single test function
pytest tests/test_text_utils.py::test_slugify_unicode
```

No build step, packaging, or install required. Tests import `text_utils` directly from the project root.

## Architecture

All utility functions live in `text_utils.py`. Tests mirror them one-to-one in `tests/test_text_utils.py`.

Two functions are pending implementation (marked with `# TODO` in `text_utils.py`):
- `truncate(text, max_length, ellipsis="...")` — truncate at last word boundary before `max_length`, appending ellipsis if truncated
- `wrap_text(text, width=80)` — hard-wrap at word boundaries, returning newline-joined string

### Conventions from existing code

- Functions are pure (no side effects, no state)
- `most_common_words` lowercases and strips non-alpha via `re.findall(r"[a-z]+", ...)` — numbers are excluded from word counts
- `slugify` uses NFKD normalization to convert accented characters to ASCII before processing
- Edge case: empty string input should return a sane zero/empty value (see existing tests)
- Tests use plain `assert` statements, no custom assertion helpers
