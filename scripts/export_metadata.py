"""Recreate machine-readable metadata from the frozen public workbook/codebook."""
from pathlib import Path
import argparse
import csv
from docx import Document
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
BLOCKS = [
    "Event identifiers", "What the institution attributed", "Time",
    "Attributed actor", "Target", "Attributing institution", "Source document",
    "Technique coding", "Response and impact", "Corroboration", "Analysis populations",
    "Extraction record", "Model judgement (excluded from analysis)",
]

def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)

def export(destination):
    workbook = load_workbook(ROOT / "data/DCFIMIEvent_v2_4_3_registries.xlsx", read_only=True, data_only=True)
    for sheet in workbook:
        write_csv(destination / "data/registries" / f"{sheet.title}.csv",
                  ([x if x is not None else "" for x in row] for row in sheet.values))
    workbook.close()
    doc = Document(ROOT / "docs/DECONSPIRATOR_D4.2_Codebook.docx")
    table_rows = [["variable", "type", "populated", "definition", "codebook_block"]]
    for block, table in zip(BLOCKS, doc.tables[9:22]):
        assert [c.text.strip() for c in table.rows[0].cells] == ["Variable", "Type", "Populated", "Definition"]
        for row in table.rows[1:]:
            table_rows.append([c.text.strip() for c in row.cells] + [block])
    assert len(table_rows) == 82, "Expected 81 variable definitions"
    write_csv(destination / "docs/data_dictionary.csv", table_rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", type=Path, default=ROOT)
    export(parser.parse_args().output_root)
