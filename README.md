# Kindle Highlights to Markdown/Anki CLI

A CLI tool to convert Kindle `My Clippings.txt` into structured Markdown, Anki decks, or Obsidian notes.

## Features
- Parse `My Clippings.txt` into structured data.
- Export to **Markdown** (one file per book).
- Export to **Anki** (importable `.txt` file).
- Export to **Obsidian** (individual `.md` files per book).
- Filter highlights by book, date, or type (e.g., notes vs. highlights).

## Installation
```bash
pip install -e .
```

## Usage
### Convert to Markdown
```bash
kindle-highlights convert --input "My Clippings.txt" --output markdown --output-dir ./output
```

### Convert to Anki
```bash
kindle-highlights convert --input "My Clippings.txt" --output anki --output-file anki_import.txt
```

### Convert to Obsidian
```bash
kindle-highlights convert --input "My Clippings.txt" --output obsidian --output-dir ./obsidian_notes
```

## Example Output
### Markdown
```markdown
# The Pragmatic Programmer: Your Journey to Mastery (Andrew Hunt)

## Highlight
**Location:** 123-124
**Date:** Monday, May 20, 2026 10:00:00 AM

The best way to learn is to teach.

---
```

### Anki
```
The Pragmatic Programmer: Your Journey to Mastery (Andrew Hunt) - Highlight;The best way to learn is to teach.

Page: 42
Location: 123-124
```

## License
MIT