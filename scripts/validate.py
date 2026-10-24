#!/usr/bin/env python3
"""
validate.py
Validates README.md and data/ecosystem.json for:
1. Entry markdown format (* **[Name](https://...)** - Description.)
2. Alphabetical sorting within each category (optionally auto-sorting with --fix)
3. Duplicate entry names within the same category
4. Synchronization between README.md and data/ecosystem.json
"""

import json
import os
import re
import sys

from sync_ecosystem import JSON_PATH, NON_CATEGORY_SECTIONS, README_PATH, parse_readme

TR_ALPHABET = "0123456789aâbcçdeêfghiıîjklmnoöpqrsştuüûvwxyz"
TR_ORDER = {ch: idx for idx, ch in enumerate(TR_ALPHABET)}


def tr_sort_key(text: str):
    # Normalize Turkish uppercase to lowercase properly
    text = text.replace("İ", "i").replace("I", "ı").lower()
    return [TR_ORDER.get(ch, ord(ch) + 1000) for ch in text]


def sort_readme_entries(content: str) -> str:
    lines = content.splitlines()
    out_lines = []
    entry_buffer = []

    entry_pattern = re.compile(r"^\*\s+\*\*\[(.+?)\]\((https?://[^\)]+)\)\*\*\s+-\s+(.+)$")

    def flush_buffer():
        nonlocal entry_buffer
        if entry_buffer:
            entry_buffer.sort(key=lambda item: tr_sort_key(item[0]))
            for _, raw_line in entry_buffer:
                out_lines.append(raw_line)
            entry_buffer = []

    for line in lines:
        m = entry_pattern.match(line.strip())
        if m:
            entry_buffer.append((m.group(1).strip(), line))
        else:
            flush_buffer()
            out_lines.append(line)
    flush_buffer()
    return "\n".join(out_lines) + "\n"


def main():
    fix_mode = "--fix" in sys.argv

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if fix_mode:
        sorted_content = sort_readme_entries(content)
        if sorted_content != content:
            with open(README_PATH, "w", encoding="utf-8") as f:
                f.write(sorted_content)
            content = sorted_content
            print("Fixed alphabetical order in README.md.")

    categories = parse_readme(content)
    errors = []

    # Check raw bullet lines in category sections that failed to match standard entry format
    in_category = False
    header_pattern = re.compile(r"^##\s+(.+)$")
    entry_pattern = re.compile(r"^\*\s+\*\*\[(.+?)\]\((https?://[^\)]+)\)\*\*\s+-\s+(.+)$")

    for line_no, line in enumerate(content.splitlines(), start=1):
        stripped = line.strip()
        h_match = header_pattern.match(stripped)
        if h_match:
            clean_title = re.sub(r"^[^\wİıĞğÜüŞşÖöÇç]+", "", h_match.group(1)).strip()
            in_category = clean_title not in NON_CATEGORY_SECTIONS
            continue

        if in_category and stripped.startswith("* "):
            e_match = entry_pattern.match(stripped)
            if not e_match:
                errors.append(
                    f"Line {line_no}: Invalid entry format -> {stripped}"
                )
            else:
                _, _, desc = e_match.groups()
                if not desc.endswith("."):
                    errors.append(
                        f"Line {line_no}: Description should end with a period '.' -> {stripped}"
                    )

    # Check sorting and duplicates per category
    for cat in categories:
        seen_names = set()
        names = [e["name"] for e in cat["entries"]]
        for name in names:
            norm = name.lower()
            if norm in seen_names:
                errors.append(f"Category '{cat['name']}': Duplicate entry '{name}'")
            seen_names.add(norm)

        sorted_names = sorted(names, key=tr_sort_key)
        if names != sorted_names:
            errors.append(
                f"Category '{cat['name']}': Entries are not in alphabetical order. "
                f"Run 'python scripts/validate.py --fix' to sort automatically."
            )

    # Check JSON sync
    if not os.path.exists(JSON_PATH):
        errors.append("data/ecosystem.json does not exist. Run 'python scripts/sync_ecosystem.py'.")
    else:
        with open(JSON_PATH, "r", encoding="utf-8") as f:
            json_data = json.load(f)
        total_readme_entries = sum(len(c["entries"]) for c in categories)
        json_entries = sum(len(c.get("entries", [])) for c in json_data.get("categories", []))
        if total_readme_entries != json_entries or len(categories) != len(json_data.get("categories", [])):
            errors.append(
                f"data/ecosystem.json is out of sync with README.md "
                f"(README: {total_readme_entries} entries, JSON: {json_entries} entries). "
                f"Run 'python scripts/sync_ecosystem.py'."
            )

    if errors:
        print("Validation failed with the following issues:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)

    total_entries = sum(len(c["entries"]) for c in categories)
    print(
        f"Validation passed! {len(categories)} categories and {total_entries} entries verified."
    )


if __name__ == "__main__":
    main()
