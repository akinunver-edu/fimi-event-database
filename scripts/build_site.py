"""Stage the static, offline-capable explorer and linked public release files."""
from pathlib import Path
import argparse
import shutil
ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "index.html", "README.md", "LICENSE", "CITATION.cff", "MANIFEST.sha256",
    "data/DCFIMIEvent_v2_4_3.csv", "data/DCFIMIEvent_v2_4_3_registries.xlsx",
    "docs/DECONSPIRATOR_D4.2.docx", "docs/DECONSPIRATOR_D4.2_Codebook.docx",
    "docs/data_dictionary.csv", "docs/RELEASE_PROVENANCE.md"
]
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, default=ROOT / "site")
    dst = p.parse_args().output.resolve()
    for rel in FILES:
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, target)
    for f in (ROOT / "data/registries").glob("*.csv"):
        target = dst / f.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f,target)
    (dst / ".nojekyll").touch()
    print(f"Staged {dst}")
if __name__ == "__main__":
    main()
