#!/usr/bin/env python3
"""
build_book.py — assembles the Thok Nath A5 book from JSON content.
X
Usage:
    python3 build_book.py [--data data/book.json] [--out ../output/thok-nath-book.html]
    python3 build_book.py --no-pdf               # HTML only, skip the PDF step
    python3 build_book.py --pdf-out mybook.pdf    # choose the PDF path explicitly

Pipeline:
    JSON (content)  ->  Jinja2 template (structure)  ->  CSS (design)  ->  single HTML file
                                                                          ->  PDF (via Chromium)

PDF page numbering
-------------------
Every "page" block in the template carries a data-matter attribute:
data-matter="front"  -> cover, title/copyright page, table of contents
data-matter="body"   -> unit openers + lessons  (this is what gets numbered)
data-matter="back"   -> back cover

To make the printed page numbers start at 1 on the first unit page and stop
at the last lesson page (i.e. front matter and the back cover carry no folio
at all), the PDF is built as three separate, isolated print passes over the
same HTML — one per data-matter value, with the other sections hidden via an
injected stylesheet before each pass. Because each pass is its own headless
Chromium print job, the browser's built-in page counter naturally restarts
at 1 for the "body" pass. The three resulting PDFs are then concatenated in
front -> body -> back order with pypdf to form the final file. This also
means no browser print-dialog chrome (URL, date/time, title) ever appears,
since Playwright's page.pdf() has that switched off by default — no manual
"Print to PDF" step is involved anywhere in this pipeline.
"""
import argparse
import json
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

BASE_DIR = Path(__file__).resolve().parent

# CSS injected before each isolated print pass: hides every page block whose
# data-matter doesn't match this pass, and blanks the running footer
# (name + page number) for the front/back matter passes so only the "body"
# pass ever prints a folio.
_MATTER_CSS = """
.book-page[data-matter]:not([data-matter="{matter}"]) {{ display: none !important; }}
{footer_override}
"""
_NO_FOOTER_OVERRIDE = """
@page {
  @bottom-left  { content: ""; }
  @bottom-right { content: ""; }
}
"""


def load_data(data_path: Path) -> dict:
    with open(data_path, "r", encoding="utf-8") as f:
        return json.load(f)


def render(data: dict, css_path: Path, template_dir: Path) -> str:
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(disabled_extensions=("j2",)),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("book.html.j2")

    css = css_path.read_text(encoding="utf-8")
    total_lessons = sum(len(u["lessons"]) for u in data["units"])

    return template.render(
        book_title=data["book_title"],
        book_subtitle=data["book_subtitle"],
        footer=data["footer"],
        author=data.get("author"),
        edition=data.get("edition"),
        copyright_year=data.get("copyright_year"),
        copyright_holder=data.get("copyright_holder"),
        copyright_notice=data.get("copyright_notice"),
        back_cover=data.get("back_cover"),
        units=data["units"],
        total_lessons=total_lessons,
        css=css,
    )


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    """Print the built HTML to PDF using headless Chromium (Playwright).

    Prints three isolated passes (front matter / unit body / back cover),
    each with the other sections hidden, then merges them with pypdf. See
    the module docstring for why: it's what makes page numbers start at 1
    on the first unit page and stop at the last lesson page, with no folio
    on the cover, title page, table of contents, or back cover.
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise SystemExit(
            "PDF export needs the 'playwright' Python package and its Chromium "
            "browser.\n  pip install playwright\n  python3 -m playwright install chromium\n"
            "Or re-run with --no-pdf to build the HTML only."
        ) from exc

    try:
        from pypdf import PdfWriter
    except ImportError as exc:
        raise SystemExit(
            "PDF export needs the 'pypdf' package to merge the printed sections.\n"
            "  pip install pypdf\n"
            "Or re-run with --no-pdf to build the HTML only."
        ) from exc

    import tempfile

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    passes = [
        ("front", _NO_FOOTER_OVERRIDE),  # cover, title/copyright page, contents
        ("body", ""),                    # unit openers + lessons — numbered
        ("back", _NO_FOOTER_OVERRIDE),   # back cover
    ]

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        part_paths = []

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(html_path.resolve().as_uri(), wait_until="networkidle")

            for matter, footer_override in passes:
                style_css = _MATTER_CSS.format(matter=matter, footer_override=footer_override)
                style_tag = page.add_style_tag(content=style_css)
                part_path = tmp_dir / f"{matter}.pdf"
                page.pdf(
                    path=str(part_path),
                    print_background=True,
                    prefer_css_page_size=True,
                    display_header_footer=False,  # no browser print chrome (URL/date/title)
                )
                # Remove this pass's style tag before the next pass so the
                # sections it hid become visible again for the next filter.
                style_tag.evaluate("el => el.remove()")
                part_paths.append(part_path)

            browser.close()

        writer = PdfWriter()
        for part_path in part_paths:
            writer.append(str(part_path))
        with open(pdf_path, "wb") as f:
            writer.write(f)


def main():
    parser = argparse.ArgumentParser(description="Build the Thok Nath A5 book.")
    parser.add_argument("--data", default=str(BASE_DIR / "data" / "book.json"))
    parser.add_argument("--css", default=str(BASE_DIR / "static" / "style.css"))
    parser.add_argument("--templates", default=str(BASE_DIR / "templates"))
    parser.add_argument("--out", default=str(BASE_DIR / "output" / "thok-nath-book.html"))
    parser.add_argument(
        "--pdf-out",
        default=None,
        help="Path for the PDF output. Defaults to the --out path with a .pdf extension.",
    )
    parser.add_argument(
        "--no-pdf",
        action="store_true",
        help="Skip PDF export and only write the HTML file.",
    )
    args = parser.parse_args()

    data = load_data(Path(args.data))
    html = render(data, Path(args.css), Path(args.templates))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")

    total_lessons = sum(len(u["lessons"]) for u in data["units"])
    print(f"Built {out_path}")
    print(f"  Units: {len(data['units'])}")
    print(f"  Lessons: {total_lessons}")
    print(f"  Size: {out_path.stat().st_size / 1024:.1f} KB")

    if args.no_pdf:
        return

    pdf_path = Path(args.pdf_out) if args.pdf_out else out_path.with_suffix(".pdf")
    try:
        render_pdf(out_path, pdf_path)
    except SystemExit as exc:
        print(f"\nSkipped PDF export: {exc}", file=sys.stderr)
        return

    print(f"Built {pdf_path}")
    print(f"  Size: {pdf_path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
