from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


LESSONS = [
    {
        "slug": "00-introdhamlanna",
        "sourceSwf": "00 introdhamlanna.swf",
        "safeSwf": "00-introdhamlanna.swf",
        "thaiTitle": "บทนำอักษรธรรมล้านนา",
        "englishTitle": "Introduction to Lanna Dhamma Script",
    },
    {
        "slug": "01-lannaalphabet",
        "sourceSwf": "01 lannaalphabet.swf",
        "safeSwf": "01-lannaalphabet.swf",
        "thaiTitle": "พยัญชนะล้านนา",
        "englishTitle": "Lanna Alphabet",
    },
    {
        "slug": "02-lannasakod",
        "sourceSwf": "02 lannasakod.swf",
        "safeSwf": "02-lannasakod.swf",
        "thaiTitle": "ตัวสะกดล้านนา",
        "englishTitle": "Lanna Final Consonants",
    },
    {
        "slug": "03-lannasara",
        "sourceSwf": "03 lannasara.swf",
        "safeSwf": "03-lannasara.swf",
        "thaiTitle": "สระล้านนา",
        "englishTitle": "Lanna Vowels",
    },
    {
        "slug": "04-lannasign",
        "sourceSwf": "04 lannasign.swf",
        "safeSwf": "04-lannasign.swf",
        "thaiTitle": "เครื่องหมายล้านนา",
        "englishTitle": "Lanna Signs",
    },
    {
        "slug": "05-lannanumeric",
        "sourceSwf": "05 lannanumeric.swf",
        "safeSwf": "05-lannanumeric.swf",
        "thaiTitle": "ตัวเลขล้านนา",
        "englishTitle": "Lanna Numerals",
    },
    {
        "slug": "06-thanks",
        "sourceSwf": "06 thanks.swf",
        "safeSwf": "06-thanks.swf",
        "thaiTitle": "ขอบคุณ",
        "englishTitle": "Thanks",
    },
]


def roots() -> tuple[Path, Path]:
    output_root = Path(__file__).resolve().parents[1]
    project_root = output_root.parent
    source_root = project_root / "80dhamlanna" / "Webflash" / "อักษรธรรม"
    return source_root, output_root


def iso_modified_time(path: Path) -> str:
    return datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="seconds")


def inspect_file(source_root: Path, lesson: dict) -> dict:
    path = source_root / lesson["sourceSwf"]
    entry = {**lesson, "sourcePath": str(path), "exists": path.exists(), "warnings": []}
    if path.exists():
        entry.update(
            {
                "sizeBytes": path.stat().st_size,
                "modifiedTime": iso_modified_time(path),
            }
        )
    else:
        entry.update({"sizeBytes": 0, "modifiedTime": ""})
        entry["warnings"].append(f"Missing SWF: {lesson['sourceSwf']}")
    return entry


def write_markdown(report: dict, output_path: Path) -> None:
    lines = [
        "# Lanna Dhamma SWF Inventory",
        "",
        f"Source folder: `{report['sourceRoot']}`",
        "",
        "| Lesson | Source SWF | Safe SWF | Size | Modified | Status |",
        "| --- | --- | --- | ---: | --- | --- |",
    ]
    for item in report["swfFiles"]:
        status = "OK" if item["exists"] else "Missing"
        lines.append(
            "| "
            + " | ".join(
                [
                    f"{item['slug']} - {item['thaiTitle']}",
                    f"`{item['sourceSwf']}`",
                    f"`{item['safeSwf']}`",
                    str(item["sizeBytes"]),
                    item["modifiedTime"] or "-",
                    status,
                ]
            )
            + " |"
        )

    warnings = [warning for item in report["swfFiles"] for warning in item["warnings"]]
    lines.extend(["", "## Warnings", ""])
    if warnings:
        lines.extend(f"- {warning}" for warning in warnings)
    else:
        lines.append("- None")
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    source_root, output_root = roots()
    output_root.mkdir(parents=True, exist_ok=True)
    print(f"Inspecting SWF folder: {source_root}")

    report = {
        "sourceRoot": str(source_root),
        "outputRoot": str(output_root),
        "swfFiles": [inspect_file(source_root, lesson) for lesson in LESSONS],
    }
    json_path = output_root / "swf_inventory.json"
    md_path = output_root / "swf_inventory.md"
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(report, md_path)

    print(f"Wrote {json_path}")
    print(f"Wrote {md_path}")
    for item in report["swfFiles"]:
        status = "OK" if item["exists"] else "MISSING"
        print(f"{item['sourceSwf']}: {status}, {item['sizeBytes']} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
