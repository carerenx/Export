#!/usr/bin/env python3
"""
PDF to Markdown converter for tricore-expert skill references.

Splits PDF documents into per-chapter Markdown files using the PDF's TOC.
Handles register tables, page headers/footers, and bit-field diagrams.

Usage:
    python3 pdf_to_markdown.py --doc tc4dx --output-dir references/md/
    python3 pdf_to_markdown.py --doc all --output-dir references/md/
    python3 pdf_to_markdown.py --list  # list available doc keys
"""

import argparse
import os
import re
import sys
import time

# ---------------------------------------------------------------------------
# Document registry — maps short keys to PDF filenames
# ---------------------------------------------------------------------------
_DOC_FILES = {
    "tc4dx":    "Infineon-AURIX-TC4Dx-UM-v01_00-EN.pdf",
    "tc48x":    "Infineon-AURIX-TC48x-UM-v00_90-EN_US.pdf",
    "tc4zx":    "Infineon-AURIX-TC4Zx-UM-v00_91-EN_US.pdf",
    "arch":     "AURIX_TC4xx_Architecture_reference_manual_v3.1.pdf",
    "debug":    "AURIX-TC4xx-debug_and_trace_UM_v01_00-EN_2024_08_16(1).pdf",
    "tc4dx_ds": "AURIX\xe2\x84\xa2 32-bit TC4Dx A-step COM.pdf",
    "tc48x_ds": "TC48xAA-step_COM_DS_v0_4.pdf",
    "tc4zx_ds": "Infineon-AURIX-TC4Zx_AA-step_COM-DS-v0.4-EN_US.pdf",
}

_DOC_META = {
    "tc4dx":    {"short": "TC4Dx UM",  "chip": "tc4dx"},
    "tc48x":    {"short": "TC48x UM",  "chip": "tc48x"},
    "tc4zx":    {"short": "TC4Zx UM",  "chip": "tc4zx"},
    "arch":     {"short": "Arch RM",   "chip": "tc4xx"},
    "debug":    {"short": "Debug UM",  "chip": "tc4xx"},
    "tc4dx_ds": {"short": "TC4Dx DS",  "chip": "tc4dx"},
    "tc48x_ds": {"short": "TC48x DS",  "chip": "tc48x"},
    "tc4zx_ds": {"short": "TC4Zx DS",  "chip": "tc4zx"},
}

# ---------------------------------------------------------------------------
# Slug mappings for user manuals
# ---------------------------------------------------------------------------
_SLUG_MAP = {
    "tc4dx": {
        3: "system_address_map", 4: "distributed_functionality",
        5: "cpu", 6: "nvm", 7: "sri", 8: "fpi", 9: "lli", 10: "sdma",
        11: "lmu", 12: "csrm", 13: "css", 14: "ppu", 15: "geth", 16: "leth",
        17: "hsphy", 18: "hssl", 19: "xspi", 20: "pcie", 21: "dre", 22: "can",
        23: "canxl", 24: "eray", 25: "asclin", 26: "sent", 27: "psi5",
        28: "psi5s", 29: "msc", 30: "sdmmc", 31: "qspi", 32: "i2c",
        33: "clock", 34: "tri", 35: "vmt", 36: "scu", 37: "pms", 38: "smm",
        39: "vtmon", 40: "scr", 41: "ir", 42: "wtu", 43: "smu", 44: "fce",
        45: "egtm", 46: "adc", 47: "debug_trace", 48: "ports", 49: "firmware",
    },
    "tc48x": {
        3: "system_address_map", 4: "distributed_functionality",
        5: "cpu", 6: "nvmr", 7: "sri", 8: "fpi", 9: "sdma", 10: "csrm",
        11: "css", 12: "geth", 13: "leth", 14: "hsphy", 15: "hssl", 16: "xspi",
        17: "dre", 18: "can", 19: "canxl", 20: "eray", 21: "asclin", 22: "sent",
        23: "psi5", 24: "psi5s", 25: "qspi", 26: "i2c", 27: "audio",
        28: "clock", 29: "tri", 30: "vmt", 31: "scu", 32: "pms", 33: "smm",
        34: "vtmon", 35: "scr", 36: "ir", 37: "wtu", 38: "smu", 39: "egtm",
        40: "gpt12", 41: "adc", 42: "debug_trace", 43: "ports", 44: "firmware",
    },
    "tc4zx": {
        3: "system_address_map", 4: "distributed_functionality",
        5: "cpu", 6: "nvmr", 7: "sri", 8: "fpi", 9: "sdma", 10: "lmu",
        11: "csrm", 12: "css", 13: "geth", 14: "leth", 15: "hsphy", 16: "hssl",
        17: "xspi", 18: "dre", 19: "can", 20: "canxl", 21: "eray", 22: "asclin",
        23: "sent", 24: "psi5", 25: "psi5s", 26: "msc", 27: "sdmmc",
        28: "qspi", 29: "i2c", 30: "audio", 31: "clock", 32: "tri",
        33: "vmt", 34: "scu", 35: "pms", 36: "smm", 37: "vtmon", 38: "scr",
        39: "ir", 40: "wtu", 41: "smu", 42: "fce", 43: "egtm", 44: "adc",
        45: "debug_trace", 46: "ports", 47: "firmware",
    },
}

# ---------------------------------------------------------------------------
# PDF discovery
# ---------------------------------------------------------------------------
_SEARCH_DIRS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "references"),
    os.path.expanduser("~/.claude/skills/tricore-expert/references"),
]


def _resolve_pdf_path(doc_key):
    filename = _DOC_FILES.get(doc_key)
    if filename is None:
        return None
    for d in _SEARCH_DIRS:
        candidate = os.path.join(d, filename)
        if os.path.exists(candidate):
            return candidate
    return None


# ---------------------------------------------------------------------------
# Text cleanup utilities
# ---------------------------------------------------------------------------

_HEADER_RE = re.compile(
    r"^(AURIX\xe2\x84\xa2 TC4[0-9A-Za-z]+ user manual|Reference manual|\d{1,2}\s{2,}[A-Za-z].*|v\d+\.\d+|\d{4}-\d{2}-\d{2})\s*$"
)

_PAGE_MARKER = "<!-- page {page} -->"


def _is_page_header_footer(line):
    """Check if a line is a page header/footer artifact."""
    stripped = line.strip()
    if not stripped:
        return False
    if _HEADER_RE.match(stripped):
        return True
    if re.match(r"^\d{1,4}$", stripped):
        return True
    return False


def _clean_page_text(text):
    """Clean raw page text by removing headers, footers, and bit diagrams."""
    lines = text.split("\n")

    clean_lines = []
    for line in lines:
        if _is_page_header_footer(line):
            continue
        clean_lines.append(line)

    result = "\n".join(clean_lines)

    # Strip bit-field diagrams (descending number sequences on separate lines)
    result = re.sub(
        r"((?:^\s*\d+\s*\n){16,32})",
        "",
        result,
        flags=re.MULTILINE,
    )

    # Collapse excessive blank lines
    result = re.sub(r"\n{3,}", "\n\n", result)

    return result.strip()


def _table_to_md(table):
    """Convert a PyMuPDF table (list of lists) to Markdown table string."""
    if not table or not any(table):
        return ""

    cleaned = []
    for row in table:
        cr = []
        for cell in row:
            if cell is None:
                cr.append("")
            else:
                cr.append(str(cell).replace("\n", " ").strip())
        cleaned.append(cr)

    if not cleaned or not cleaned[0]:
        return ""

    num_cols = max(len(r) for r in cleaned)

    for r in cleaned:
        while len(r) < num_cols:
            r.append("")

    col_widths = [0] * num_cols
    for r in cleaned:
        for i, cell in enumerate(r):
            col_widths[i] = max(col_widths[i], len(cell))

    col_widths = [max(w, 3) for w in col_widths]

    def _pad(s, w):
        return s + " " * (w - len(s))

    lines = []
    lines.append("| " + " | ".join(_pad(cleaned[0][i], col_widths[i]) for i in range(num_cols)) + " |")
    lines.append("| " + " | ".join("-" * col_widths[i] for i in range(num_cols)) + " |")
    for row in cleaned[1:]:
        lines.append("| " + " | ".join(_pad(row[i], col_widths[i]) for i in range(num_cols)) + " |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Page extraction
# ---------------------------------------------------------------------------

def _extract_page_tables(page):
    """Extract tables from a page as Markdown strings."""
    tables = []
    try:
        tf = page.find_tables()
        for t in tf:
            data = t.extract()
            if data and len(data) >= 2:
                md = _table_to_md(data)
                if md:
                    tables.append(md)
    except Exception:
        pass
    return tables


def _extract_page(page):
    """Extract text and tables from a single page. Returns (text, tables)."""
    try:
        raw_text = page.get_text()
    except Exception:
        return "", []

    text = _clean_page_text(raw_text)
    tables = _extract_page_tables(page)
    return text, tables


# ---------------------------------------------------------------------------
# Chapter splitting
# ---------------------------------------------------------------------------

def _get_level1_toc(toc):
    """Extract level-1 TOC entries."""
    return [e for e in toc if e[0] == 1]


def _resolve_slug(doc_key, chapter_num, title):
    """Resolve a chapter to a filename slug."""
    if doc_key in _SLUG_MAP and chapter_num in _SLUG_MAP[doc_key]:
        return _SLUG_MAP[doc_key][chapter_num]
    slug = title.lower()
    slug = re.sub(r"^\d+[\.\s]*", "", slug)
    slug = re.sub(r"[^a-z0-9\s]", "", slug)
    slug = re.sub(r"\s+", "_", slug).strip("_")
    return slug[:50]


def _build_chapters(toc, total_pages):
    """Build chapter ranges from TOC."""
    level1 = _get_level1_toc(toc)
    if not level1:
        return []

    chapters = []
    for i, entry in enumerate(level1):
        level, title, page1 = entry
        start0 = page1 - 1
        if i + 1 < len(level1):
            end0 = level1[i + 1][2] - 1
        else:
            end0 = total_pages
        chapters.append((title, start0, end0))

    return chapters


def _extract_chapter_number(title):
    """Extract numeric chapter number from title."""
    m = re.match(r"^(\d+)\s", title)
    if m:
        return int(m.group(1))
    return None


# ---------------------------------------------------------------------------
# Main conversion logic
# ---------------------------------------------------------------------------

def convert_doc(doc_key, output_dir, max_chars_per_page=None):
    """Convert a single PDF document to per-chapter Markdown files."""
    pdf_path = _resolve_pdf_path(doc_key)
    if pdf_path is None:
        print(f"ERROR: PDF not found for '{doc_key}' ({_DOC_FILES[doc_key]})")
        return False

    import fitz

    meta = _DOC_META[doc_key]
    filename = _DOC_FILES[doc_key]

    doc = fitz.open(pdf_path)
    toc = doc.get_toc()
    total_pages = len(doc)

    if not toc:
        print(f"WARNING: No TOC found in {filename}, converting as single file")
        chapters = [("Full Document", 0, total_pages)]
    else:
        chapters = _build_chapters(toc, total_pages)

    if not chapters:
        print(f"ERROR: Could not determine chapters for {filename}")
        doc.close()
        return False

    # Group chapters
    front_chapters = []
    numbered_chapters = []
    back_chapters = []

    for title, start0, end0 in chapters:
        ch_num = _extract_chapter_number(title)
        if ch_num is not None:
            numbered_chapters.append((ch_num, title, start0, end0))
        elif any(kw in title.lower() for kw in ["about", "table of contents", "overview"]):
            front_chapters.append((title, start0, end0))
        elif any(kw in title.lower() for kw in ["revision", "disclaimer", "product related", "history"]):
            back_chapters.append((title, start0, end0))
        else:
            if start0 < (total_pages * 0.05):
                front_chapters.append((title, start0, end0))
            else:
                back_chapters.append((title, start0, end0))

    # Build final chapter list
    to_convert = []

    if front_chapters:
        start = min(c[1] for c in front_chapters)
        end = max(c[2] for c in front_chapters)
        to_convert.append(("00_front_matter", "Front Matter", None, start, end))

    for ch_num, title, start0, end0 in numbered_chapters:
        slug = _resolve_slug(doc_key, ch_num, title)
        stem = f"{ch_num:02d}_{slug}"
        to_convert.append((stem, title, ch_num, start0, end0))

    if back_chapters:
        start = min(c[1] for c in back_chapters)
        end = max(c[2] for c in back_chapters)
        to_convert.append(("99_back_matter", "Back Matter", None, start, end))

    # Create output directory
    doc_output_dir = os.path.join(output_dir, doc_key)
    os.makedirs(doc_output_dir, exist_ok=True)

    stats = {
        "files_written": 0,
        "total_pages": 0,
        "total_tables": 0,
        "error_pages": 0,
        "total_size_bytes": 0,
    }

    for stem, title, ch_num, start0, end0 in to_convert:
        output_path = os.path.join(doc_output_dir, f"{stem}.md")

        page_range = f"{start0 + 1}-{end0}"
        header = f"""---
source: {filename}
doc_short: {meta['short']}
chapter: {ch_num if ch_num else 'N/A'}
title: {title}
pages: {page_range}
chip: {meta['chip']}
generated: 2026-04-21
---

# {title}

[Original PDF pages {page_range}]

"""

        chapter_content = []
        chapter_tables = 0
        chapter_errors = 0

        for page_num in range(start0, end0):
            if page_num >= total_pages:
                break

            page = doc[page_num]
            text, tables = _extract_page(page)

            chapter_content.append(f"\n{_PAGE_MARKER.format(page=page_num + 1)}\n")

            if tables:
                chapter_tables += len(tables)
                for t in tables:
                    chapter_content.append(f"\n{t}\n")
                if text and len(text) > 100:
                    chapter_content.append(f"\n{text}\n")
            elif text:
                chapter_content.append(f"\n{text}\n")
            else:
                chapter_errors += 1
                chapter_content.append(f"\n<!-- EXTRACTION ERROR: page {page_num + 1} -->\n")

        content = header + "".join(chapter_content)

        if max_chars_per_page:
            pass

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)

        file_size = os.path.getsize(output_path)
        stats["files_written"] += 1
        stats["total_pages"] += end0 - start0
        stats["total_tables"] += chapter_tables
        stats["error_pages"] += chapter_errors
        stats["total_size_bytes"] += file_size

        print(f"  {stem}.md  ({file_size / 1024:.0f} KB, {end0 - start0} pages, {chapter_tables} tables)")

    doc.close()

    print(f"\n=== Conversion Report: {meta['short']} ===")
    print(f"  Source: {filename} ({total_pages} pages)")
    print(f"  Files written: {stats['files_written']}")
    print(f"  Total pages: {stats['total_pages']}")
    print(f"  Total tables: {stats['total_tables']}")
    print(f"  Error pages: {stats['error_pages']}")
    print(f"  Total output: {stats['total_size_bytes'] / 1024 / 1024:.1f} MB")
    print(f"  Output dir: {doc_output_dir}")
    print()

    return True


def main():
    parser = argparse.ArgumentParser(description="Convert TC4xx PDFs to Markdown")
    parser.add_argument("--doc", default=None,
                        help="Document key (tc4dx, tc48x, tc4zx, arch, debug, tc4dx_ds, tc48x_ds, tc4zx_ds, all)")
    parser.add_argument("--output-dir", default=None,
                        help="Output directory (default: <skill_dir>/references/md/)")
    parser.add_argument("--max-chars", type=int, default=None,
                        help="Max chars per page (unused, reserved)")
    parser.add_argument("--list", action="store_true", help="List available documents")

    args = parser.parse_args()

    if args.list:
        print("Available documents:")
        for key, fname in sorted(_DOC_FILES.items()):
            meta = _DOC_META[key]
            path = _resolve_pdf_path(key)
            size_str = ""
            if path:
                size_mb = os.path.getsize(path) / 1024 / 1024
                size_str = f" ({size_mb:.1f} MB)"
                status = "FOUND"
            else:
                status = "NOT FOUND"
            print(f"  {key:12s}  {meta['short']:10s}  {fname[:60]}  [{status}]{size_str}")
        return

    skill_dir = os.path.dirname(os.path.abspath(__file__))
    if args.output_dir:
        output_dir = args.output_dir
    else:
        output_dir = os.path.join(skill_dir, "references", "md")

    os.makedirs(output_dir, exist_ok=True)

    if not args.doc and not args.list:
        parser.error("--doc is required (use --list to see available documents)")

    if args.doc == "all":
        doc_keys = list(_DOC_FILES.keys())
    else:
        doc_keys = [args.doc]

    for doc_key in doc_keys:
        if doc_key not in _DOC_FILES:
            print(f"ERROR: Unknown doc key '{doc_key}'. Use --list to see available.")
            continue

        print(f"\n{'=' * 60}")
        print(f"Converting: {doc_key} ({_DOC_FILES[doc_key]})")
        print(f"{'=' * 60}")

        t0 = time.time()
        success = convert_doc(doc_key, output_dir, max_chars_per_page=args.max_chars)
        elapsed = time.time() - t0

        if success:
            print(f"  Elapsed: {elapsed:.1f}s")
        else:
            print(f"  FAILED after {elapsed:.1f}s")

    print("\nDone.")


if __name__ == "__main__":
    main()
