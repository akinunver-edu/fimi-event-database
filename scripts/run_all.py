"""Verify the release and reproduce the five supported D4.2 report figures."""
from pathlib import Path
import argparse
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data/DCFIMIEvent_v2_4_3.csv"
def run(*args, cwd=ROOT):
    subprocess.run([sys.executable, *map(str,args)], cwd=cwd, check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    run(ROOT / "scripts/verify_release.py")
    run(ROOT / "scripts/reproduce_figures.py", CSV)
    with tempfile.TemporaryDirectory() as directory:
        tmp = Path(directory)
        run(ROOT / "scripts/export_metadata.py", "--output-root", tmp)
        rels = [Path("docs/data_dictionary.csv")] + [
            p.relative_to(ROOT) for p in (ROOT / "data/registries").glob("*.csv")]
        for rel in rels:
            if (tmp / rel).read_bytes() != (ROOT / rel).read_bytes():
                raise SystemExit(f"Regenerated metadata differs: {rel}")
        shutil.copyfile(CSV, tmp / CSV.name)
        run(ROOT / "scripts/make_figures.py", cwd=tmp)
        for name in ("fig03.png", "fig05.png", "fig09.png", "fig10.png", "fig13.png", "figure_numbers.json"):
            shutil.copyfile(tmp / name, output / name)
    print(f"Verified metadata and reproduced five report figures in {output}")

if __name__ == "__main__":
    main()
