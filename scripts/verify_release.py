"""Verify the frozen CSV, portal incident view, metadata and release manifest."""
import csv
import hashlib
import json
from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = "737f23bea8fabfd312c5903730d2b9022be7e6cd9eaeb09a5ae30bcaa26fa649"
DATA = ROOT / "data/DCFIMIEvent_v2_4_3.csv"
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)
def require(test, message):
    if not test:
        raise SystemExit(message)
    print("PASS", message)

class LocalLinks(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []
    def handle_starttag(self, tag, attrs):
        if tag in ("a", "link", "script"):
            self.links += [v for k, v in attrs if k in ("href", "src") and v]

def main():
    require(sha(DATA) == EXPECTED, "Frozen release CSV SHA-256")
    fields, rows = csv_rows(DATA)
    require(len(rows) == 3131 and len(fields) == 81, "3,131 documentary rows; 81 variables")
    primary = {r["incident_uid"]: r for r in rows if r["is_primary"] == "1"}
    require(len(primary) == 3029 and sum(r["is_primary"] == "1" for r in rows) == 3029,
            "3,029 distinct primary incidents")
    primary_events = Counter(r["event_id"] for r in rows if r["is_primary"] == "1")
    require(set(primary_events) == {r["event_id"] for r in rows} and all(n == 1 for n in primary_events.values()),
            "Every event_id cluster has exactly one primary row")
    require(len({r["source_doc_id"] for r in rows}) == 534, "534 source-document identifiers")
    require(sum(r["corroborated_independent"] == "1" for r in primary.values()) == 30,
            "Strict independent corroboration: 30")
    require(sum(r["corroborated"] == "1" for r in primary.values()) == 61,
            "Broad corroboration: 61")
    require(sum(r["analysis_include_target"] == "1" for r in primary.values()) == 2912,
            "Target-analysis population: 2,912")
    require(sum(r["analysis_include_latency"] == "1" for r in primary.values()) == 2708,
            "Latency-analysis population: 2,708")
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    data, _ = json.JSONDecoder().raw_decode(html.split("const DATA = ", 1)[1])
    require(data["meta"]["dataset_version"] == "2.4.3" and
            data["meta"]["sha256_full_file"] == EXPECTED and
            data["meta"]["n_rows"] == len(rows) and data["meta"]["n_events"] == len(primary),
            "Portal metadata matches frozen release")
    portal = data["recs"]
    require(len(portal) == len(primary) and {r["id"] for r in portal} == set(primary),
            "All portal incident identifiers match the CSV primary view")
    require(all(r["t"] == primary[r["id"]]["event_title"] for r in portal),
            "All portal incident titles match the CSV")
    require(all(r["d"] == primary[r["id"]]["event_description"][:420] for r in portal),
            "All portal descriptions match the original 420-character excerpts")
    require(all(r["q"] == primary[r["id"]]["supporting_quote"] for r in portal),
            "All portal quotations match the primary CSV rows")
    _, dictionary = csv_rows(ROOT / "docs/data_dictionary.csv")
    require(len(dictionary) == 81 and {r["variable"] for r in dictionary} == set(fields),
            "All 81 CSV fields documented in machine-readable dictionary")
    for name, expected in {"institutions":97, "source_identities":108, "documents":534,
                           "aliases":212, "corrections":47}.items():
        _, registry = csv_rows(ROOT / f"data/registries/{name}.csv")
        require(len(registry) == expected, f"Registry: {name}, {expected} records")
    links = LocalLinks(); links.feed(html)
    local = [unquote(urlsplit(x).path) for x in links.links
             if not urlsplit(x).scheme and not x.startswith("#") and urlsplit(x).path]
    require(all((ROOT / link).is_file() for link in local), "All static portal download links resolve")
    manifest = ROOT / "MANIFEST.sha256"
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            digest, relative = line.split("  ", 1)
            require(sha(ROOT / relative) == digest, f"Manifest: {relative}")
    print("Release verification passed.")

if __name__ == "__main__":
    main()
