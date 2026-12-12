#!/usr/bin/env python3
"""Prepare a local, reviewable Dot policy payload. No network calls."""
import argparse
import datetime as dt
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = {
    "locations", "terms", "earliest_start", "latest_end", "degree_level",
    "expected_graduation", "role_priorities", "excluded_roles",
    "screening_keywords", "posting_age_days",
}
LISTS = {"locations", "terms", "role_priorities", "excluded_roles", "screening_keywords"}
BLOCK = r"<!-- SCREENING_EXPORT_START -->\s*```json\s+(.*?)\n```\s*<!-- SCREENING_EXPORT_END -->"
SECRET = re.compile(r"@|\b(?:password|passcode|bearer|api[_ -]?key|secret[_ -]?key)\b|https?://|/(?:Users|home)/|\b\d{3}-\d{2}-\d{4}\b", re.I)

def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def headings(markdown):
    """Keep the ordered topic names while ignoring examples in fenced blocks."""
    plain = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "", markdown)
    return re.findall(r"(?m)^#{1,6} .+$", plain)

def check_profile_format(master, template):
    if headings(master) != headings(template):
        raise ValueError("Keep the numbered topics and exact heading order in personal_preference.example.md.")
    if "| Term | Reference |" not in master:
        raise ValueError("Keep the terms table from personal_preference.example.md.")

def build(master, instructions):
    matches = re.findall(BLOCK, master, re.S)
    if (len(matches) != 1 or master.count("<!-- SCREENING_EXPORT_START -->") != 1
            or master.count("<!-- SCREENING_EXPORT_END -->") != 1):
        raise ValueError("Expected exactly one well-formed screening export block.")
    def strict_object(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError("Duplicate screening field.")
            out[key] = value
        return out
    data = json.loads(matches[0], object_pairs_hook=strict_object)
    if not isinstance(data, dict) or set(data) != FIELDS:
        raise ValueError("Screening block does not match the approved field list.")
    for k in LISTS:
        values = data[k]
        if not isinstance(values, list) or (k != "excluded_roles" and not values):
            raise ValueError(f"Invalid or missing screening list: {k}")
    for k in ("degree_level", "earliest_start", "latest_end", "expected_graduation"):
        if not isinstance(data[k], str):
            raise ValueError(f"Invalid screening field: {k}")
    values = [v for k in LISTS for v in data[k]] + [data["degree_level"]]
    if any(not isinstance(v, str) or not v.strip() or len(v) > 180 or
           "REPLACE_ME" in v.upper() or SECRET.search(v) for v in values):
        raise ValueError("A screening field is blank, unfilled, or may contain private data.")
    if not re.fullmatch(r"\d{4}-\d{2}", data["expected_graduation"]):
        raise ValueError("Expected graduation must use YYYY-MM.")
    dt.date.fromisoformat(data["expected_graduation"] + "-01")
    for k in ("earliest_start", "latest_end"):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data[k]):
            raise ValueError(f"{k} must use YYYY-MM-DD.")
    if dt.date.fromisoformat(data["earliest_start"]) > dt.date.fromisoformat(data["latest_end"]):
        raise ValueError("Start must be no later than end.")
    if type(data["posting_age_days"]) is not int or not 1 <= data["posting_age_days"] <= 365:
        raise ValueError("Posting age must be an integer from 1 to 365.")
    modules = (
        ("1.1 Career fit and exclusions", ("role_priorities", "excluded_roles")),
        ("1.2 Eligibility, timing and posting age", ("locations", "terms", "earliest_start",
          "latest_end", "degree_level", "expected_graduation", "posting_age_days")),
        ("1.3 Discovery sources and scoped exceptions", ("screening_keywords",)),
    )
    prefs = ("# Approved screening preferences\n\n"
             "## Purpose, boundary and section map\n\n"
             "This cloud copy contains only approved screening criteria. "
             "Use it with the paired instructions and the Dashboard's approved source catalog. "
             "See [§1](#1-role-screening-rules) for fit, eligibility and discovery.\n\n"
             "| Term | Meaning |\n| --- | --- |\n"
             "| Posting age | Maximum days since the employer's verified posting or repost. |\n"
             "| Screening keywords | Terms for the required independent role searches. |\n\n"
             "## 1. Role screening rules\n")
    for title, keys in modules:
        prefs += f"\n### {title}\n\n" + "".join(
            f"- {key}: {json.dumps(data[key], ensure_ascii=False)}\n" for key in keys
        )
    return {"schema_version": 1, "master_sha256": sha(master),
            "instructions_markdown": instructions, "preferences_markdown": prefs,
            "instructions_sha256": sha(instructions), "preferences_sha256": sha(prefs)}

def validate_sources(value):
    rows = value.get("sources", [])
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a non-empty approved source list.")
    ids, orders = set(), set()
    modes = {"official_board", "gmail_alerts", "recommendations_and_search", "aggregator"}
    for row in rows:
        key = row.get("id", "")
        order = row.get("order")
        group = row.get("group", "")
        url = urlsplit(row.get("url", ""))
        if (not re.fullmatch(r"source-[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in ids
                or type(order) is not int or order < 1 or not group or (group, order) in orders
                or url.scheme != "https" or not url.hostname or url.username or url.password
                or not row.get("name") or row.get("mode") not in modes):
            raise ValueError("Invalid source, discovery mode, URL, order, or duplicate ID.")
        ids.add(key)
        orders.add((group, order))
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-format", action="store_true", help="Check the local profile and optional connection headings without exporting.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    root = args.root.resolve()
    master, instructions = root / "personal_preference.md", root / "screening" / "AGENTS.md"
    try:
        templates = Path(__file__).resolve().parent.parent
        profile_template = (templates / "personal_preference.example.md").read_text(encoding="utf-8")
        check_profile_format(master.read_text(encoding="utf-8"), profile_template)
        connection = root / "local" / "connection.md"
        if connection.exists():
            example = templates / "local.example" / "connection.example.md"
            if headings(connection.read_text(encoding="utf-8")) != headings(example.read_text(encoding="utf-8")):
                raise ValueError("Keep the exact headings from the connection template.")
        if args.check_format:
            print("Local document structure matches the templates.")
            return
        before = [p.read_bytes() for p in (master, instructions)]
        check_profile_format(before[0].decode("utf-8"), profile_template)
        data = build(*(x.decode("utf-8") for x in before))
        validate_sources(json.loads((root / "local/sources.json").read_text(encoding="utf-8")))
        if before != [p.read_bytes() for p in (master, instructions)]:
            raise ValueError("Input changed during capture; regenerate.")
        path = root / "local/screening-package.json"
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp.replace(path)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"Export stopped: {exc}\n")
    print("Prepared local/screening-package.json. Review it before publishing.")

if __name__ == "__main__":
    main()
