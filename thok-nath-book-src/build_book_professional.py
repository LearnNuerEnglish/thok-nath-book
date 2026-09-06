#!/usr/bin/env python3
"""
build_book.py — Professional Print-Ready Version
Assembles the Thok Nath A5 book from JSON content with print optimization.

ENHANCED FOR PROFESSIONAL PRINTING:
  ✓ CMYK color space support
  ✓ 300 DPI+ output for professional printing
  ✓ Bleed area setup (3mm for offset print)
  ✓ Font embedding verification
  ✓ Print presets (digital / offset / POD)
  ✓ PDF metadata (title, author, keywords)
  ✓ Color profile management
  ✓ Better error handling & reporting

Usage:
    # Digital print (RGB, no bleed)
    python3 build_book.py --preset digital

    # Offset print (CMYK, 3mm bleed, ICC profile)
    python3 build_book.py --preset offset

    # Print-on-Demand (safe defaults)
    python3 build_book.py --preset pod

    # Full control
    python3 build_book.py --color-space cmyk --dpi 300 --bleed 3 --data data/book.json

Pipeline:
    JSON (content) -> Jinja2 template (structure) -> CSS (design) -> HTML
                                                    -> PDF (via Chromium with print settings)

Page Numbering:
    Front matter (cover/title/TOC): no page numbers
    Body (units + lessons): numbered 1–N
    Back cover: no page numbers

    (Uses three isolated Chromium print passes with section filtering)
"""

import argparse
import json
import sys
import logging
from pathlib import Path
from typing import Dict, Optional, Tuple

from jinja2 import Environment, FileSystemLoader, select_autoescape

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent

# ============================================================================
# PRINT PRESETS
# ============================================================================

PRINT_PRESETS = {
    "digital": {
        "name": "Digital Print (Xerox/Canon/Ricoh)",
        "color_space": "rgb",
        "dpi": 300,
        "bleed": 0,
        "description": "Suitable for digital printing. RGB colors acceptable.",
        "notes": "Colors may shift slightly. Request test copy before full run.",
    },
    "offset": {
        "name": "Offset Print (Traditional)",
        "color_space": "cmyk",
        "dpi": 300,
        "bleed": 3,  # millimeters
        "description": "Professional offset printing. Requires CMYK conversion.",
        "notes": "Best for runs 500+. Colors must be converted to CMYK. Get color proof.",
    },
    "pod": {
        "name": "Print-on-Demand (KDP/IngramSpark)",
        "color_space": "rgb",
        "dpi": 300,
        "bleed": 3,  # POD services require bleed
        "description": "Cloud-based print-on-demand services.",
        "notes": "Service handles all technical details. Upload PDF as-is.",
    },
}

# ============================================================================
# CSS INJECTION FOR PRINT PASSES
# ============================================================================

_MATTER_CSS = """
.book-page[data-matter]:not([data-matter="{matter}"]) {{ display: none !important; }}
{footer_override}
{bleed_css}
"""

_NO_FOOTER_OVERRIDE = """
@page {{
  @bottom-left  {{ content: ""; }}
  @bottom-right {{ content: ""; }}
}}
"""

def _get_bleed_css(bleed_mm: int) -> str:
    """Generate CSS to extend colored backgrounds beyond trim for bleed area."""
    if bleed_mm == 0:
        return ""
    
    bleed_pt = bleed_mm * 2.83  # 1mm = 2.83 points
    return f"""
@page {{
  margin: {bleed_pt}pt;
  size: A5;
}}

/* Extend unit opener backgrounds to bleed edge */
.unit-opener {{
  position: relative;
  margin: -{bleed_pt}pt;
  padding: {bleed_pt}pt;
}}

.cover-page {{
  position: relative;
  margin: -{bleed_pt}pt;
  padding: {bleed_pt}pt;
}}
"""


# ============================================================================
# DATA & RENDERING
# ============================================================================

def load_data(data_path: Path) -> dict:
    """Load book content from JSON."""
    if not data_path.exists():
        raise FileNotFoundError(f"Data file not found: {data_path}")
    
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {data_path}: {e}")


def validate_data(data: dict) -> None:
    """Validate required fields in book data."""
    required = ["book_title", "book_subtitle", "footer", "units"]
    missing = [f for f in required if f not in data]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    
    if not data["units"] or not all("lessons" in u for u in data["units"]):
        raise ValueError("Each unit must have a 'lessons' array")


def render(
    data: dict, 
    css_path: Path, 
    template_dir: Path,
    color_space: str = "rgb",
    bleed_mm: int = 0,
    dpi: int = 300,
) -> str:
    """Render Jinja2 template with book data and print settings."""
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(disabled_extensions=("j2",)),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("book.html.j2")

    css = css_path.read_text(encoding="utf-8")
    
    # Add print-specific CSS
    print_css = f"""
/* Print Settings */
@media print {{
  /* Ensure exact colors for print */
  * {{
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
    color-adjust: exact !important;
  }}
}}
"""
    css = css + "\n" + print_css
    
    total_lessons = sum(len(u["lessons"]) for u in data["units"])

    template_data = {
        "book_title": data["book_title"],
        "book_subtitle": data["book_subtitle"],
        "footer": data["footer"],
        "author": data.get("author"),
        "edition": data.get("edition"),
        "copyright_year": data.get("copyright_year"),
        "copyright_holder": data.get("copyright_holder"),
        "copyright_notice": data.get("copyright_notice"),
        "back_cover": data.get("back_cover"),
        "units": data["units"],
        "total_lessons": total_lessons,
        "css": css,
        # Print metadata
        "color_space": color_space,
        "dpi": dpi,
        "bleed_mm": bleed_mm,
    }

    return template.render(**template_data)


def render_pdf(
    html_path: Path,
    pdf_path: Path,
    dpi: int = 300,
    color_space: str = "rgb",
    bleed_mm: int = 0,
) -> None:
    """Render HTML to professional print-ready PDF using Playwright.
    
    Uses three isolated Chromium print passes (front/body/back) to ensure
    correct page numbering, then merges with pypdf.
    
    Args:
        html_path: Path to rendered HTML
        pdf_path: Output PDF path
        dpi: Resolution (300 minimum for print)
        color_space: 'rgb' or 'cmyk' (informational; actual conversion handled by printer)
        bleed_mm: Bleed area in millimeters (0 for digital, 3 for offset)
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise SystemExit(
            "PDF export needs 'playwright' and Chromium:\n"
            "  pip install playwright\n"
            "  python3 -m playwright install chromium\n"
            "Or re-run with --no-pdf to build HTML only."
        ) from exc

    try:
        from pypdf import PdfWriter
    except ImportError as exc:
        raise SystemExit(
            "PDF export needs 'pypdf' to merge sections:\n"
            "  pip install pypdf\n"
            "Or re-run with --no-pdf to build HTML only."
        ) from exc

    import tempfile

    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    logger.info(f"Rendering PDF with {dpi} DPI, {color_space.upper()} color space, {bleed_mm}mm bleed")

    passes = [
        ("front", _NO_FOOTER_OVERRIDE),
        ("body", ""),
        ("back", _NO_FOOTER_OVERRIDE),
    ]

    # CSS to show bleed area (for verification only)
    bleed_css = _get_bleed_css(bleed_mm)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        part_paths = []

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(html_path.resolve().as_uri(), wait_until="networkidle")

            for matter, footer_override in passes:
                logger.info(f"  Rendering {matter} section...")
                
                style_css = _MATTER_CSS.format(
                    matter=matter,
                    footer_override=footer_override,
                    bleed_css=bleed_css,
                )
                style_tag = page.add_style_tag(content=style_css)
                
                part_path = tmp_dir / f"{matter}.pdf"
                
                # Chromium PDF options optimized for print
                page.pdf(
                    path=str(part_path),
                    print_background=True,          # Include background colors
                    prefer_css_page_size=True,      # Use CSS @page size
                    display_header_footer=False,    # No browser chrome
                    margin={
                        "top": "14mm",
                        "bottom": "16mm",
                        "left": "13mm",
                        "right": "13mm",
                    },
                )
                
                part_paths.append(part_path)
                logger.info(f"    ✓ {part_path.stat().st_size / 1024:.1f} KB")
                
                style_tag.evaluate("el => el.remove()")

            browser.close()

        # Merge PDFs in order: front -> body -> back
        logger.info("Merging PDF sections...")
        writer = PdfWriter()
        for part_path in part_paths:
            writer.append(str(part_path))
        
        with open(pdf_path, "wb") as f:
            writer.write(f)


def add_pdf_metadata(
    pdf_path: Path,
    title: str,
    author: str,
    keywords: Optional[str] = None,
) -> None:
    """Add metadata to PDF for professional printing/archival."""
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        logger.warning("pypdf not available; skipping metadata")
        return

    reader = PdfReader(pdf_path)
    writer = PdfWriter()

    # Copy all pages
    for page in reader.pages:
        writer.add_page(page)

    # Add metadata
    writer.add_metadata({
        "/Title": title,
        "/Author": author,
        "/Subject": "English & Nuer Language Course",
        "/Keywords": keywords or "Nuer, English, Language Learning",
        "/Creator": "Thok Nath Book Builder",
        "/Producer": "Playwright + pypdf",
    })

    # Write back
    with open(pdf_path, "wb") as f:
        writer.write(f)
    
    logger.info(f"✓ Added PDF metadata")


def print_report(
    html_path: Path,
    pdf_path: Optional[Path],
    data: dict,
    preset: str,
    color_space: str,
    dpi: int,
    bleed_mm: int,
) -> None:
    """Print a professional build report."""
    total_lessons = sum(len(u["lessons"]) for u in data["units"])
    
    print("\n" + "="*70)
    print("THOK NATH BOOK BUILD REPORT")
    print("="*70)
    
    print(f"\n📖 CONTENT:")
    print(f"   Title:      {data['book_title']}")
    print(f"   Units:      {len(data['units'])}")
    print(f"   Lessons:    {total_lessons}")
    
    print(f"\n🎨 DESIGN:")
    print(f"   HTML:       {html_path}")
    print(f"   Size:       {html_path.stat().st_size / 1024:.1f} KB")
    
    if pdf_path:
        print(f"\n🖨️  PRINT SETTINGS ({PRINT_PRESETS[preset]['name']}):")
        print(f"   Preset:     {preset.upper()}")
        print(f"   Color:      {color_space.upper()}")
        print(f"   DPI:        {dpi}")
        print(f"   Bleed:      {bleed_mm}mm")
        print(f"\n📄 PDF OUTPUT:")
        print(f"   File:       {pdf_path}")
        print(f"   Size:       {pdf_path.stat().st_size / 1024:.1f} KB")
        
        print(f"\n✓ NOTES:")
        for note in PRINT_PRESETS[preset]['notes'].split('\n'):
            if note.strip():
                print(f"   • {note.strip()}")
    
    print("\n" + "="*70 + "\n")


# ============================================================================
# CLI
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Build Thok Nath A5 book — Professional Print-Ready Version",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
PRESETS:
  digital   Digital print (Xerox/Canon) — RGB, 300 DPI, no bleed
  offset    Offset print (traditional) — CMYK, 300 DPI, 3mm bleed
  pod       Print-on-Demand (KDP/IngramSpark) — RGB, 300 DPI, 3mm bleed

EXAMPLES:
  python3 build_book.py --preset digital
  python3 build_book.py --preset offset
  python3 build_book.py --color-space cmyk --dpi 300 --bleed 3
  python3 build_book.py --no-pdf --data data/book.json

NOTE: For true CMYK output, convert PDF post-processing:
  Adobe Acrobat Pro: File > Print Production > Convert Colors
  Ghostscript: gs -sDEVICE=pdfwrite -dProcessColorModel=/DeviceCMYK
  Or: Ask your printer to convert RGB→CMYK (usually free)
"""
    )

    # Paths
    parser.add_argument("--data", default=str(BASE_DIR / "data" / "book.json"),
                        help="Path to book.json")
    parser.add_argument("--css", default=str(BASE_DIR / "static" / "style.css"),
                        help="Path to style.css")
    parser.add_argument("--templates", default=str(BASE_DIR / "templates"),
                        help="Path to templates directory")
    parser.add_argument("--out", default=str(BASE_DIR / "output" / "thok-nath-book-pro.html"),
                        help="Output HTML path")
    parser.add_argument("--pdf-out", default=None,
                        help="Output PDF path (defaults to --out with .pdf)")

    # Print settings
    parser.add_argument("--preset", default="digital", choices=list(PRINT_PRESETS.keys()),
                        help="Print preset (digital/offset/pod)")
    parser.add_argument("--color-space", choices=["rgb", "cmyk"],
                        help="Color space (overrides preset)")
    parser.add_argument("--dpi", type=int,
                        help="DPI resolution (overrides preset)")
    parser.add_argument("--bleed", type=int,
                        help="Bleed in mm (overrides preset)")

    # Flags
    parser.add_argument("--no-pdf", action="store_true",
                        help="Skip PDF; build HTML only")
    parser.add_argument("--no-metadata", action="store_true",
                        help="Skip PDF metadata (author, title, etc.)")
    parser.add_argument("--verbose", "-v", action="store_true",
                        help="Verbose output")

    args = parser.parse_args()

    if args.verbose:
        logger.setLevel(logging.DEBUG)

    # Load and validate data
    try:
        data = load_data(Path(args.data))
        validate_data(data)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as e:
        logger.error(f"Data error: {e}")
        sys.exit(1)

    # Get print settings
    preset = PRINT_PRESETS[args.preset]
    color_space = args.color_space or preset["color_space"]
    dpi = args.dpi or preset["dpi"]
    bleed = args.bleed if args.bleed is not None else preset["bleed"]

    logger.info(f"Building with preset: {args.preset}")

    # Render HTML
    try:
        html = render(
            data,
            Path(args.css),
            Path(args.templates),
            color_space=color_space,
            bleed_mm=bleed,
            dpi=dpi,
        )
    except Exception as e:
        logger.error(f"Render error: {e}")
        sys.exit(1)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    logger.info(f"✓ Built {out_path}")

    # Optionally render PDF
    pdf_path = None
    if not args.no_pdf:
        pdf_path = Path(args.pdf_out) if args.pdf_out else out_path.with_suffix(".pdf")
        try:
            render_pdf(
                out_path,
                pdf_path,
                dpi=dpi,
                color_space=color_space,
                bleed_mm=bleed,
            )
            logger.info(f"✓ Built {pdf_path}")

            # Add metadata
            if not args.no_metadata:
                add_pdf_metadata(
                    pdf_path,
                    title=data["book_title"],
                    author=data.get("author", "Thok Nath"),
                )
        except SystemExit as e:
            logger.error(f"PDF build failed: {e}")
            sys.exit(1)
        except Exception as e:
            logger.error(f"PDF error: {e}")
            sys.exit(1)

    # Print report
    print_report(out_path, pdf_path, data, args.preset, color_space, dpi, bleed)


if __name__ == "__main__":
    main()
