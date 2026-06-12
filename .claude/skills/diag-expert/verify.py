#!/usr/bin/env python3
"""
diag-expert skill verification script.

Checks that the skill is properly deployed with all required files,
and reports the status of reference Markdown files.

Usage:
    python3 verify.py
"""

import os
import sys
import glob

SKILL_DIR = os.path.dirname(os.path.abspath(__file__))


def check_file(name, path, required=True):
    exists = os.path.exists(path)
    size = os.path.getsize(path) if exists else 0
    status = "\033[32mOK\033[0m" if exists else ("\033[31mMISSING\033[0m" if required else "\033[33mOPTIONAL\033[0m")
    size_str = f" ({size / 1024:.1f} KB)" if exists else ""
    print(f"  [{status}] {name:40s} {os.path.relpath(path, SKILL_DIR)}{size_str}")
    return exists if required else True


def check_ref_dir(rel_path):
    full = os.path.join(SKILL_DIR, rel_path)
    if not os.path.isdir(full):
        print(f"  [\033[31mMISSING\033[0m] Directory {rel_path}")
        return [], 0

    md_files = []
    for root, dirs, files in os.walk(full):
        for f in files:
            if f.endswith(".md"):
                md_files.append(os.path.join(root, f))

    total_size = sum(os.path.getsize(f) for f in md_files)
    print(f"  [\033[32mOK\033[0m] Directory {rel_path}/  ({len(md_files)} files, {total_size / 1024 / 1024:.1f} MB)")
    return md_files, total_size


def main():
    print("=" * 60)
    print("diag-expert Skill Verification")
    print("=" * 60)
    print(f"Skill directory: {SKILL_DIR}")
    print()

    # Required files
    print("--- Core Files ---")
    all_ok = True
    all_ok &= check_file("SKILL.md", os.path.join(SKILL_DIR, "SKILL.md"))
    all_ok &= check_file("pdf_to_markdown.py", os.path.join(SKILL_DIR, "pdf_to_markdown.py"))
    print()

    # Optional files
    print("--- Tools ---")
    check_file("verify.py (this script)", os.path.join(SKILL_DIR, "verify.py"), required=False)
    print()

    # Reference data
    print("--- Reference Markdown Directories ---")
    all_refs_present = True
    total_files = 0
    total_mb = 0

    ref_base = os.path.join(SKILL_DIR, "references", "md")
    expected_dirs = [
        "diag_uds", "diag_autosar_dcm", "diag_autosar_dem",
    ]

    for d in expected_dirs:
        rel = os.path.join("references", "md", d)
        full = os.path.join(ref_base, d)
        if os.path.isdir(full):
            files, size = check_ref_dir(rel)
            total_files += len(files)
            total_mb += size / 1024 / 1024
        else:
            print(f"  [\033[31mMISSING\033[0m] Directory {rel}/")
            all_refs_present = False

    print()
    if total_files > 0:
        print(f"  Total: {total_files} Markdown files, {total_mb:.1f} MB across {len(expected_dirs)} document sets")
    else:
        print(f"  \033[33mNo reference Markdown files found. Run pdf_to_markdown.py to convert PDFs.\033[0m")

    # Check also for tricore-expert CAN references (shared dependency)
    print()
    print("--- Shared Dependencies ---")
    tricore_refs = [
        "tricore-expert/references/md/tc4dx/22_can.md",
        "tricore-expert/references/md/tc48x/18_can.md",
        "tricore-expert/references/md/tc4zx/19_can.md",
    ]
    tricore_skill = os.path.join(os.path.dirname(SKILL_DIR), "tricore-expert")
    for rel_path in tricore_refs:
        full = os.path.join(os.path.dirname(SKILL_DIR), rel_path)
        if os.path.exists(full):
            size_kb = os.path.getsize(full) / 1024
            print(f"  [\033[32mOK\033[0m] Shared: {rel_path} ({size_kb:.0f} KB)")
        else:
            print(f"  [\033[33mNOT FOUND\033[0m] Shared: {rel_path} (optional — CAN HW info)")
    print()

    # Summary
    print("--- Summary ---")
    if all_ok:
        print("\033[32mCore files: OK\033[0m")
    else:
        print("\033[31mCore files: MISSING — skill will not load\033[0m")

    if all_refs_present:
        print("\033[32mReference data: OK\033[0m")
    else:
        print("\033[33mReference data: Incomplete — convert diagnostic PDFs with pdf_to_markdown.py\033[0m")

    print()
    if all_ok and all_refs_present:
        print("\033[32mReady. Use /diag-expert in Claude Code to ask diagnostic questions.\033[0m")
    elif all_ok:
        print("\033[33mCore files ready. Need reference Markdown data to function fully.\033[0m")
    else:
        print("\033[31mSkill deployment incomplete.\033[0m")


if __name__ == "__main__":
    main()
