#!/usr/bin/env python3
"""
PDF to Markdown converter for diag-expert skill references.

Splits diagnostic-related PDF documents into per-chapter Markdown files.
Handles UDS standards (ISO 14229, 15765), AUTOSAR DCM/DEM/FIM specifications,
Infineon MCAL CAN driver manuals, and diagnostic application notes.

Usage:
    python3 pdf_to_markdown.py --doc diag_uds --output-dir references/md/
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
# These are the expected filenames for diagnostic reference documents
# ---------------------------------------------------------------------------
_DOC_FILES = {
    "diag_uds":     "182-ISO 14229-1-2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 1 Specification and requirements.pdf",
    "diag_uds_2":   "183-ISO 14229-2 2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 2 Session layer services.pdf",
    "diag_uds_can": "184-ISO 14229-3 2012 Road vehicles -- Unified diagnostic services (UDS) -- Part 3 Unified diagnostic services on CAN implementation (UDSonCAN).pdf",
    "diag_uds_fr":  "185-ISO 14229-4 2012 Road vehicles -- Unified diagnostic services (UDS) -- Part 4 Unified diagnostic services on FlexRay implementation (UDSonFR).pdf",
    "diag_uds_ip":  "186-ISO 14229-5 2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 5 Unified diagnostic services on Internet Protocol implementation (UDSonIP).pdf",
    "diag_uds_k":   "187-ISO 14229-6 2013 Road vehicles -- Unified diagnostic services (UDS) -- Part 6 Unified diagnostic services on K-Line implementation (UDSonK-Line).pdf",
    "diag_uds_lin": "188-ISO 14229-7 2015 Road vehicles -- Unified diagnostic services (UDS) -- Part 7 UDS on local interconnect network (UDSonLIN).pdf",
    "diag_autosar_dcm_r2511":   "AUTOSAR_CP_SWS_DiagnosticCommunicationManager.pdf",
    "diag_autosar_dcm_r422":    "AUTOSAR_SWS_DiagnosticCommunicationManager.pdf",
    "diag_autosar_dem_r2511":   "AUTOSAR_CP_SWS_DiagnosticEventManager.pdf",
    "diag_autosar_dem_r422":    "AUTOSAR_SWS_DiagnosticEventManager.pdf",
}

_DOC_META = {
    "diag_uds":           {"short": "UDS 14229-1",   "category": "protocol", "subdir": "diag_uds"},
    "diag_uds_2":         {"short": "UDS 14229-2",   "category": "protocol", "subdir": "diag_uds"},
    "diag_uds_can":       {"short": "UDSonCAN",      "category": "protocol", "subdir": "diag_uds"},
    "diag_uds_fr":        {"short": "UDSonFR",       "category": "protocol", "subdir": "diag_uds"},
    "diag_uds_ip":        {"short": "UDSonIP",       "category": "protocol", "subdir": "diag_uds"},
    "diag_uds_k":         {"short": "UDSonK-Line",   "category": "protocol", "subdir": "diag_uds"},
    "diag_uds_lin":       {"short": "UDSonLIN",      "category": "protocol", "subdir": "diag_uds"},
    "diag_autosar_dcm_r2511": {"short": "DCM R25-11", "category": "autosar", "subdir": "diag_autosar_dcm"},
    "diag_autosar_dcm_r422":  {"short": "DCM R4.2.2", "category": "autosar", "subdir": "diag_autosar_dcm"},
    "diag_autosar_dem_r2511": {"short": "DEM R25-11", "category": "autosar", "subdir": "diag_autosar_dem"},
    "diag_autosar_dem_r422":  {"short": "DEM R4.2.2", "category": "autosar", "subdir": "diag_autosar_dem"},
}

# ---------------------------------------------------------------------------
# Slug mappings — chapter number to file slug
# These are placeholders; actual chapters depend on the specific PDF TOC
# ---------------------------------------------------------------------------
_SLUG_MAP = {
    "diag_autosar_dcm": {
        1: "introduction", 2: "dependencies", 3: "session_handling",
        4: "ecureset", 5: "readdata", 6: "writedata", 7: "readdtc",
        8: "cleardtc", 9: "routine", 10: "security", 11: "comcontrol",
        12: "testerpresent", 13: "controldtc", 14: "memory",
        15: "ioctrl", 16: "internal_interfaces", 17: "dem_interface",
        18: "config_parameters",
    },
    "diag_autosar_dem": {
        1: "introduction", 2: "events", 3: "dtc_status",
        4: "freezeframe", 5: "eventmemory", 6: "debounce",
        7: "dcm_interface", 8: "fim_interface", 9: "config",
        10: "nvram",
    },
}

# ---------------------------------------------------------------------------
# PDF discovery
# ---------------------------------------------------------------------------
_SEARCH_DIRS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "references"),
    os.path.expanduser("~/.claude/skills/diag-expert/references"),
    # DiagRefDoc — actual PDF source directory
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "DiagRefDoc"),
    # ISO 14229 PDFs are in this subdir
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "DiagRefDoc", "ISO14229"),
    # AUTOSAR DCM PDFs
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "DiagRefDoc", "Dcm", "standards", "R25-11", "CP"),
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "DiagRefDoc", "Dcm", "standards", "R4.2.2", "CP"),
    # AUTOSAR DEM PDFs
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "DiagRefDoc", "Dem", "standards", "R25-11", "CP"),
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "DiagRefDoc", "Dem", "standards", "R4.2.2", "CP"),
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
    r"^(AUTOSAR|ISO |UDS |Diagnostic|v\d+\.\d+|\d{4}-\d{2}-\d{2})\s*$"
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
    """Clean raw page text by removing headers, footers."""
    lines = text.split("\n")

    clean_lines = []
    for line in lines:
        if _is_page_header_footer(line):
            continue
        clean_lines.append(line)

    result = "\n".join(clean_lines)

    # Strip bit-field diagrams (for register descriptions in MCAL docs)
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
        elif any(kw in title.lower() for kw in ["about", "table of contents", "overview", "introduction"]):
            front_chapters.append((title, start0, end0))
        elif any(kw in title.lower() for kw in ["revision", "disclaimer", "history", "appendix"]):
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

    # Create output directory — use subdir if defined in meta, otherwise doc_key
    output_subdir = meta.get("subdir", doc_key)
    doc_output_dir = os.path.join(output_dir, output_subdir)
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
category: {meta['category']}
chapter: {ch_num if ch_num else 'N/A'}
title: {title}
pages: {page_range}
generated: 2026-06-12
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
    parser = argparse.ArgumentParser(description="Convert diagnostic PDFs to Markdown")
    parser.add_argument("--doc", default=None,
                        help="Document key (diag_uds, diag_autosar_dcm, diag_autosar_dem, diag_autosar_can, diag_mcal_can, diag_app, diag_lin, all)")
    parser.add_argument("--output-dir", default=None,
                        help="Output directory (default: <skill_dir>/references/md/)")
    parser.add_argument("--max-chars", type=int, default=None,
                        help="Max chars per page (unused, reserved)")
    parser.add_argument("--list", action="store_true", help="List available documents")

    args = parser.parse_args()

    if args.list:
        print("Available diagnostic documents:")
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
            print(f"  {key:20s}  {meta['short']:20s}  {fname[:60]}  [{status}]{size_str}")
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
