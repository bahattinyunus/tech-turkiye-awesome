#!/usr/bin/env python3
"""
sync_ecosystem.py
Parses README.md categories and entries, updates data/ecosystem.json,
and refreshes the ecosystem statistics block in README.md.
"""

import json
import os
import re
from datetime import date

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README_PATH = os.path.join(ROOT_DIR, "README.md")
JSON_PATH = os.path.join(ROOT_DIR, "data", "ecosystem.json")
GUIDES_DIR = os.path.join(ROOT_DIR, "docs", "guides")

NON_CATEGORY_SECTIONS = {
    "Proje Yapısı ve Rehberler",
    "Proje Yapısı",
    "İçindekiler",
    "Otomasyon ve Veri Kullanımı",
    "Katkıda Bulunma",
    "Lisans",
}


def slugify(title: str) -> str:
    # Remove leading emojis and whitespace
    clean = re.sub(r"^[^\w\sİıĞğÜüŞşÖöÇç]+", "", title).strip().lower()
    tr_map = str.maketrans("ıİğĞüÜşŞöÖçÇ", "iigguussoocc")
    clean = clean.translate(tr_map)
    clean = re.sub(r"[^a-z0-9\s-]", "", clean)
    clean = re.sub(r"[\s-]+", "-", clean).strip("-")
    return clean


def parse_readme(content: str):
    categories = []
    current_cat = None

    header_pattern = re.compile(r"^##\s+(.+)$")
    entry_pattern = re.compile(r"^\*\s+\*\*\[(.+?)\]\((https?://[^\)]+)\)\*\*\s+-\s+(.+)$")

    for line in content.splitlines():
        line_stripped = line.strip()
        h_match = header_pattern.match(line_stripped)
        if h_match:
            raw_title = h_match.group(1).strip()
            clean_title = re.sub(r"^[^\wİıĞğÜüŞşÖöÇç]+", "", raw_title).strip()
            if clean_title in NON_CATEGORY_SECTIONS:
                current_cat = None
                continue
            current_cat = {
                "id": slugify(clean_title),
                "name": clean_title,
                "raw_title": raw_title,
                "description": "",
                "entries": [],
            }
            categories.append(current_cat)
            continue

        if current_cat is not None:
            e_match = entry_pattern.match(line_stripped)
            if e_match:
                name, url, desc = e_match.groups()
                current_cat["entries"].append(
                    {
                        "name": name.strip(),
                        "url": url.strip(),
                        "description": desc.strip(),
                    }
                )
            elif (
                not current_cat["description"]
                and not current_cat["entries"]
                and line_stripped
                and not line_stripped.startswith(">")
                and not line_stripped.startswith("[")
                and not line_stripped.startswith("#")
            ):
                current_cat["description"] = line_stripped

    return categories


def main():
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    categories = parse_readme(content)
    total_categories = len(categories)
    total_entries = sum(len(cat["entries"]) for cat in categories)
    guide_files = [
        f for f in os.listdir(GUIDES_DIR) if f.endswith(".md")
    ] if os.path.exists(GUIDES_DIR) else []
    total_guides = len(guide_files)

    # Update README stats block if present
    stats_block = (
        f"<!-- STATS_START -->\n"
        f"> 📊 **Ekosistem Özeti:** **{total_categories}** Kategori | "
        f"**{total_entries}** Şirket, Girişim ve Program | "
        f"**{total_guides}** Kapsamlı Sektör Rehberi\n"
        f"<!-- STATS_END -->"
    )
    new_content, count = re.subn(
        r"<!-- STATS_START -->.*?<!-- STATS_END -->",
        stats_block,
        content,
        flags=re.DOTALL,
    )
    if count > 0 and new_content != content:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Updated README.md stats block.")

    ecosystem_data = {
        "project": "tech-turkiye-awesome",
        "last_updated": date.today().isoformat(),
        "stats": {
            "total_categories": total_categories,
            "total_entries": total_entries,
            "total_guides": total_guides,
        },
        "categories": [
            {
                "id": cat["id"],
                "name": cat["name"],
                "description": cat["description"],
                "count": len(cat["entries"]),
                "entries": cat["entries"],
            }
            for cat in categories
        ],
    }

    os.makedirs(os.path.dirname(JSON_PATH), exist_ok=True)
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(ecosystem_data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(
        f"Successfully synced {total_entries} entries across {total_categories} categories to data/ecosystem.json."
    )


if __name__ == "__main__":
    main()
