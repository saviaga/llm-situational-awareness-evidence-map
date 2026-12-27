#!/usr/bin/env python3
"""Validate data/atlas.json and compare it with the evidence-map docs.

data/atlas.json is the source for the Safety Evals Atlas page on saviaga.com.
It has the same shape as the site's src/data/safety-evals-atlas-data.json, plus
two fields per entry: "source" (evidence-map, methods-map, or paper-library)
and the optional "onSite" (false for a map entry not shown on the site).

The script:
  1. validates data/atlas.json against data/atlas.schema.json (standard library only);
  2. checks that entry ids are unique, and that topic, secondaryTopics, and
     statusDetail are consistent;
  3. compares entries with source "evidence-map" against docs/02 (papers, lab
     reports, system cards), docs/05 (benchmarks), and docs/07 (the OWASP
     framework and the agenda): entries missing on either side, and title,
     link, and statusDetail mismatches;
  4. warns when an entry with another source matches a map entry.

Usage (from the repo root or any directory):
    python3 scripts/check_atlas.py [--data PATH] [--strict]

--data    check another file instead of data/atlas.json (for testing).
--strict  exit with status 1 when drift is found (schema errors, duplicate
          ids, and inconsistent topics always exit with status 1).

If data/atlas.json does not exist, the script says so and exits with status 0.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "data" / "atlas.schema.json"
DEFAULT_DATA = ROOT / "data" / "atlas.json"
DOC02 = ROOT / "docs" / "02-papers-by-question.md"
DOC05 = ROOT / "docs" / "05-benchmarks.md"
DOC07 = ROOT / "docs" / "07-references.md"

URL_RE = re.compile(r"https?://[^\s;,\]]+")
def urls_in(text: str) -> list[str]:
    return [clean_url(u) for u in URL_RE.findall(text or "")]


def clean_url(url: str) -> str:
    url = url.rstrip(".")
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1]
    return url


# ---------------------------------------------------------------- schema

def _type_ok(value, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def validate(instance, schema: dict, root: dict, path: str, errors: list[str]) -> None:
    """Minimal JSON Schema check covering the keywords used in atlas.schema.json."""
    if "$ref" in schema:
        ref = schema["$ref"]
        if not ref.startswith("#/"):
            errors.append(f"{path}: unsupported $ref {ref}")
            return
        target = root
        for part in ref[2:].split("/"):
            target = target[part]
        validate(instance, target, root, path, errors)
        return

    expected = schema.get("type")
    if expected is not None:
        types = expected if isinstance(expected, list) else [expected]
        if not any(_type_ok(instance, t) for t in types):
            errors.append(f"{path}: expected {expected}, got {type(instance).__name__}")
            return

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} is not one of {schema['enum']}")

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{path}: must not be empty")
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            errors.append(f"{path}: {instance!r} does not match {schema['pattern']}")

    if isinstance(instance, dict):
        for key in schema.get("required", []):
            if key not in instance:
                errors.append(f"{path}: missing required field {key!r}")
        props = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for key, value in instance.items():
            if key in props:
                validate(value, props[key], root, f"{path}.{key}", errors)
            elif extra is False:
                errors.append(f"{path}: unexpected field {key!r}")
            elif isinstance(extra, dict):
                validate(value, extra, root, f"{path}.{key}", errors)

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{path}: needs at least {schema['minItems']} item(s)")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{path}: allows at most {schema['maxItems']} item(s)")
        items = schema.get("items")
        if isinstance(items, dict):
            for i, value in enumerate(instance):
                validate(value, items, root, f"{path}[{i}]", errors)


# ---------------------------------------------------------------- docs

def norm_url(url: str) -> str:
    u = url.strip().rstrip("/.,").lower()
    u = re.sub(r"^https?://(www\.)?", "", u)
    m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", u)
    if m:
        return "arxiv:" + m.group(1)
    m = re.search(r"doi\.org/(10\.\S+)", u)
    if m:
        d = m.group(1)
        mm = re.match(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", d)
        return "arxiv:" + mm.group(1) if mm else "doi:" + d
    return u


def norm_text(text: str) -> str:
    t = unicodedata.normalize("NFKC", text or "").strip().rstrip(".")
    return re.sub(r"\s+", " ", t).casefold()


def strip_citation(heading: str) -> str:
    """Drop a trailing citation such as '(Berglund et al., 2023)' from a heading."""
    return re.sub(r"\s*\([^()]*\b\d{4}[a-z]?\)\s*$", "", heading).strip()


def norm_title(title: str) -> str:
    t = unicodedata.normalize("NFKD", strip_citation(title)).casefold()
    return re.sub(r"[^a-z0-9]", "", t)


def split_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_docs() -> list[dict]:
    items: list[dict] = []

    text = DOC02.read_text(encoding="utf-8")
    for block in re.split(r"\n(?=#### )", text)[1:]:
        heading = block.split("\n", 1)[0][5:].strip()
        fields = {m.group(1): m.group(2).strip()
                  for m in re.finditer(r"^- \*\*(.+?):\*\* (.*)$", block, re.M)}
        urls = [fields.get("Link", "")] + urls_in(fields.get("Also", ""))
        items.append({
            "where": "docs/02",
            "title": strip_citation(heading),
            "short": None,
            "urls": [u for u in urls if u],
            "status": fields.get("Evidence status", ""),
        })

    bench_refs = parse_refs("Benchmarks")
    for line in DOC05.read_text(encoding="utf-8").split("\n"):
        if not line.startswith("| ") or line.startswith("| Name"):
            continue
        cells = split_cells(line)
        if len(cells) < 5 or set(cells[0]) <= set(":- "):
            continue
        name = cells[0]
        urls = urls_in(cells[3])
        ref = match_ref(bench_refs, urls, strip_citation(name))
        if ref:
            urls = urls + ref["urls"]
        items.append({
            "where": "docs/05",
            "title": ref["title"] if ref else strip_citation(name),
            "short": strip_citation(name),
            "urls": urls,
            "status": cells[4],
        })

    for section, pred in (("Reports and system cards", lambda c: "OWASP" in c),
                          ("Agendas and position papers", lambda c: True)):
        for ref in parse_refs(section):
            if pred(ref["cite"]):
                items.append({
                    "where": "docs/07",
                    "title": ref["title"],
                    "short": None,
                    "urls": ref["urls"],
                    "status": ref["status"],
                })
    return items

def reference_title(cite: str) -> str:
    """Title of an APA 7 reference: the italic title, or the sentence after the year."""
    # Conference and journal articles: the title is plain text and the container is italic.
    # Books, reports, preprints, and software: the title itself is italic.
    if not re.search(r"\.\s+In\s+\*", cite):
        tm = re.search(r"\*([^*]+)\*", cite)
        if tm:
            return tm.group(1).strip().rstrip(".")
    ym = re.search(r"\(\d{4}[a-z]?(?:,[^)]*)?\)\.\s*", cite)
    rest = cite[ym.end():] if ym else cite
    # The title ends at the first ". " that is followed by a capital letter or by "In ".
    m = re.match(r"(.+?)\.\s+(?=[A-Z\[])", rest)
    return (m.group(1) if m else rest).strip().rstrip(".")


def parse_refs(section_prefix: str) -> list[dict]:
    refs: list[dict] = []
    lines = DOC07.read_text(encoding="utf-8").split("\n")
    section = None
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^### (.*)", line)
        if m:
            section = m.group(1)
        elif line.startswith("- ") and section and section.startswith(section_prefix):
            cite = line[2:]
            fields = {}
            j = i + 1
            while j < len(lines) and lines[j].startswith("  "):
                mm = re.match(r"\s+\*\*(.+?):\*\* (.*)", lines[j])
                if mm:
                    fields[mm.group(1)] = mm.group(2).strip()
                j += 1
            title = reference_title(cite)
            urls = [fields.get("Canonical link", "")] + urls_in(fields.get("Also", ""))
            refs.append({"cite": cite, "title": title.strip().rstrip("."),
                         "urls": [u for u in urls if u],
                         "status": fields.get("Status", "")})
            i = j
            continue
        i += 1
    return refs


def match_ref(refs: list[dict], urls: list[str], short: str):
    keys = {norm_url(u) for u in urls}
    for ref in refs:
        if keys & {norm_url(u) for u in ref["urls"]}:
            return ref
    s = norm_title(short)
    for ref in refs:
        if s and s in norm_title(ref["title"]):
            return ref
    return None


# ---------------------------------------------------------------- compare

def main() -> int:
    ap = argparse.ArgumentParser(description="Validate data/atlas.json and compare it with the docs.")
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA)
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()

    data_path = args.data
    if not data_path.exists():
        rel = data_path.relative_to(ROOT) if data_path.is_absolute() and ROOT in data_path.parents else data_path
        print(f"{rel} has not been created yet; it is added in step 2 (migrating the site's atlas entries). Nothing to check.")
        return 0

    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        data = json.loads(data_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: could not read JSON: {exc}")
        return 1

    errors: list[str] = []
    validate(data, schema, schema, "$", errors)
    entries = data.get("entries", []) if isinstance(data, dict) else []
    entries = [e for e in entries if isinstance(e, dict)]

    ids = Counter(e.get("id") for e in entries if "id" in e)
    dup = sorted(str(k) for k, v in ids.items() if v > 1)
    for d in dup:
        errors.append(f"duplicate entry id {d!r}")

    topics = {t.get("name") for t in data.get("topics", []) if isinstance(t, dict)} if isinstance(data, dict) else set()
    for e in entries:
        label = e.get("id", "?")
        names = [e.get("topic")] + list(e.get("secondaryTopics") or [])
        for n in names:
            if isinstance(n, str) and n not in topics:
                errors.append(f"entry {label!r}: topic {n!r} is not in topics[].name")
        if len(names) != len(set(names)):
            errors.append(f"entry {label!r}: topic repeated in secondaryTopics")

    print(f"Checked {data_path.name}: {len(entries)} entries.")
    if errors:
        print(f"\nSchema and consistency errors ({len(errors)}):")
        for err in errors:
            print(f"  - {err}")
    else:
        print("Schema and consistency: OK (valid against data/atlas.schema.json, ids unique, topics consistent).")

    by_source = Counter(e.get("source", "(missing)") for e in entries)
    hidden = [e for e in entries if e.get("onSite") is False]
    print("By source: " + ", ".join(f"{k} {v}" for k, v in sorted(by_source.items())))
    print(f"Marked onSite: false: {len(hidden)}" + (" (" + ", ".join(str(e.get('id')) for e in hidden) + ")" if hidden else ""))
    print(f"Shown on the site: {len(entries) - len(hidden)}")

    docs = parse_docs()
    doc_index: dict[str, int] = {}
    for i, it in enumerate(docs):
        for u in it["urls"]:
            doc_index.setdefault(norm_url(u), i)

    def find_doc(entry) -> int | None:
        url = entry.get("url")
        if isinstance(url, str) and norm_url(url) in doc_index:
            return doc_index[norm_url(url)]
        t = norm_title(str(entry.get("title", "")))
        for i, it in enumerate(docs):
            if t and (t == norm_title(it["title"]) or (it["short"] and t == norm_title(it["short"]))):
                return i
        return None

    em = [e for e in entries if e.get("source") == "evidence-map"]
    other = [e for e in entries if e.get("source") != "evidence-map"]
    matched: dict[int, dict] = {}
    data_only: list[dict] = []
    twice: list[str] = []
    for e in em:
        i = find_doc(e)
        if i is None:
            data_only.append(e)
        elif i in matched:
            twice.append(f"{e.get('id')} and {matched[i].get('id')} both match {docs[i]['where']} '{docs[i]['title']}'")
        else:
            matched[i] = e

    title_mm, link_mm, status_mm = [], [], []
    for i, e in matched.items():
        it = docs[i]
        t = norm_title(str(e.get("title", "")))
        ok_title = t == norm_title(it["title"]) or (it["short"] and t == norm_title(it["short"]))
        if it["where"] == "docs/05" and it["short"]:
            ok_title = ok_title or t.startswith(norm_title(it["short"]))
        if not ok_title:
            title_mm.append((e.get("id"), e.get("title"), it["where"], it["title"], it["short"]))
        if norm_url(str(e.get("url", ""))) not in {norm_url(u) for u in it["urls"]}:
            link_mm.append((e.get("id"), e.get("url"), it["where"], it["urls"]))
        if norm_text(str(e.get("statusDetail", ""))) != norm_text(it["status"]):
            status_mm.append((e.get("id"), e.get("statusDetail"), it["where"], it["status"]))

    docs_only = [docs[i] for i in range(len(docs)) if i not in matched]
    mislabeled = []
    for e in other:
        i = find_doc(e)
        if i is not None:
            mislabeled.append((e.get("id"), e.get("source"), docs[i]["where"], docs[i]["title"]))

    print(f"\nComparison of source=evidence-map entries ({len(em)}) with the docs "
          f"({len(docs)} map entries: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(d['where'] for d in docs).items())) + "):")
    print(f"  matched: {len(matched)}")

    def section(title: str, rows: list, fmt) -> None:
        print(f"  {title}: {len(rows)}")
        for r in rows:
            print("    - " + fmt(r))

    section("in the docs but not in data/atlas.json (source=evidence-map)", docs_only,
            lambda d: f"{d['where']}: {d['title']}" + (f" [{d['urls'][0]}]" if d["urls"] else ""))
    section("source=evidence-map in data/atlas.json but not in the docs", data_only,
            lambda e: f"{e.get('id')}: {e.get('title')} [{e.get('url')}]")
    section("matched twice", twice, str)
    section("title mismatches", title_mm,
            lambda r: f"{r[0]}: data '{r[1]}' vs {r[2]} '{r[3]}'" + (f" (short name '{r[4]}')" if r[4] else ""))
    section("link mismatches", link_mm,
            lambda r: f"{r[0]}: data {r[1]} vs {r[2]} {', '.join(r[3])}")
    section("statusDetail mismatches", status_mm,
            lambda r: f"{r[0]}: data '{r[1]}' vs {r[2]} '{r[3]}'")
    section("warnings: entries with another source that match a map entry", mislabeled,
            lambda r: f"{r[0]} (source {r[1]}) matches {r[2]} '{r[3]}'")

    drift = len(docs_only) + len(data_only) + len(twice) + len(title_mm) + len(link_mm) + len(status_mm)
    print(f"\nDrift items: {drift}.")
    if errors:
        return 1
    if drift and args.strict:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
