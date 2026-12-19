#!/usr/bin/env python3
"""記録帳のデータを作る。リポジトリの .md から site/data/content.json を作る。

使い方: python3 site/build.py
更新のたびに、これを1回実行してから、Artifactを再公開する。
"""
import datetime
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "data" / "content.json"

# (id, グループ, ファイル名)
DOCS = [
    ("store-ratings", "店舗", "store-ratings.md"),
    ("store-selection", "店舗", "store-selection-2026-11-27.md"),
    ("aeonmall", "店舗", "aeonmall-sourcing.md"),
    ("donki", "店舗", "donki-sourcing.md"),
    ("homecenter", "店舗", "homecenter-sourcing.md"),
    ("homecenter-tips", "店舗", "homecenter-sourcing-tips-2026-11-09.md"),
    ("daily-goods", "店舗", "daily-goods-homekitchen-sourcing.md"),
    ("food", "店舗", "food-sourcing.md"),
    ("beginner-store", "店舗", "beginner-store-sourcing-guide.md"),
    ("store-video", "店舗", "store-comparison-video-notes.md"),
    ("denno-sedori", "電脳", "denno-sedori.md"),
    ("denno-auto", "電脳", "denno-repeat-automation-system.md"),
    ("denno-doukou", "電脳", "denno-repeat-doukou-2026-09-18.md"),
    ("reference-doukou", "電脳", "reference-note-densou-doukou.md"),
    ("seller-research", "電脳", "seller-research-plan.md"),
    ("workshop-0918", "勉強会・メモ", "beginner-workshop-2026-09-18.md"),
    ("catalog-workshop", "勉強会・メモ", "amazon-catalog-creation-workshop.md"),
    ("diptyque", "勉強会・メモ", "study-session-2026-10-15-diptyque-example.md"),
    ("self-delivery", "勉強会・メモ", "self-delivery-pricing.md"),
    ("brand-avoid", "勉強会・メモ", "brand-restrictions-avoid-list.md"),
]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def title_of(md, fallback):
    for line in md.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def main():
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    docs = []
    for doc_id, group, name in DOCS:
        path = ROOT / name
        if not path.exists():
            print("見つからない:", name)
            continue
        md = path.read_text(encoding="utf-8")
        docs.append({"id": doc_id, "group": group, "file": name,
                     "title": title_of(md, name), "md": md})
    content = {
        "updated": now.strftime("%Y-%m-%d %H:%M"),
        "daily": read("daily-log.md"),
        "wins": read("wins-note.md"),
        "ops": read("operations-notes-2026-10.md"),
        "docs": docs,
    }
    OUT.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    days = len(re.findall(r"^## ", content["daily"], re.M))
    print("書き出し:", OUT, "/ 日々の記録の見出し", days, "件 / 資料", len(docs), "件 /",
          round(OUT.stat().st_size / 1024), "KB")


if __name__ == "__main__":
    main()
