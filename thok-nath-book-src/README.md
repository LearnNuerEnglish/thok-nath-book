# Thok Nath — Book Build System

A clean pipeline that turns structured JSON into a modern A5 print-ready HTML book.

## Structure
```
data/book.json         content only — units → lessons → dialogues/discussion/patterns/activity
templates/book.html.j2 Jinja2 template — page structure/layout logic
static/style.css       design system — colors, type, A5 page rules, chat-bubble dialogue
build_book.py          build script — renders JSON + template + CSS into one HTML file
```

## Usage
```bash
pip install jinja2 --break-system-packages
python3 build_book.py
# -> output/thok-nath-book.html
```

## Current contents
4 units, 30 lessons:
- Unit 1: Everyday Life (Lessons 1–8)
- Unit 2: Trips & Friends (Lessons 9–16)
- Unit 3: Weekend Adventures (Lessons 17–22)
- Unit 4: Everyday Fun (Lessons 23–30)

## Editing content
Open `data/book.json`. Each unit has `number`, `title`, `local_title`, and a `lessons` array.
Each lesson supports:
- `dialogues`: list of {title (optional), exchanges: [{s: speaker, side: "a"|"b", en, nu}]}
- `discussion`: list of {en, nu}
- `patterns`: list of {en, nu}
- `activity`: optional {en, nu} — a class-activity callout (e.g. a game)

Add a new lesson by appending an object to a unit's `lessons` array, or a new unit by
appending to `units` — the book, table of contents, and page numbering all rebuild
automatically.

## Printing to PDF
Open the generated HTML in Chrome → Print → "Save as PDF" → paper size A5,
margins "Default", background graphics ON.
