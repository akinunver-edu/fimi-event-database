# The DE-CONSPIRATOR FIMI Attribution Event Dataset

**Deliverable D4.2 · Work Package 4 · Public release v2.4.3 · 30 September 2026**

A documentary event dataset of published institutional attributions of foreign information manipulation and interference (FIMI), compiled within [DE-CONSPIRATOR](https://deconspirator.eu/), a Horizon Europe Research and Innovation Action (Grant Agreement [101132671](https://cordis.europa.eu/project/id/101132671)). The deliverable was issued by Özyeğin University; its main authors are Akın Ünver and Azade Eryiğit.

**The dataset measures published attributions, not the actual occurrence or prevalence of FIMI.** Institutional reporting practices, coverage, definitions and delays shape the observed record. The dataset preserves the claims made by its source institutions; it does not independently establish that each attributed incident took place as described.

## Explore and download

| Resource | Description |
| --- | --- |
| [Interactive FIMI Attribution Explorer](index.html) | Standalone browser-based explorer of the 3,029 primary incidents, with filters, time series, actors, reporting institutions, geographic patterns, network comparisons and selection downloads. |
| [Dataset CSV](data/DCFIMIEvent_v2_4_3.csv) | Frozen release: 3,131 documentary rows, 3,029 distinct incidents and 81 variables. |
| [Registries workbook](data/DCFIMIEvent_v2_4_3_registries.xlsx) | Institution, source-identity, document, alias and correction registers. |
| [Deliverable D4.2](docs/DECONSPIRATOR_D4.2.docx) | Report v1.2: rationale, data construction, validation, findings, limitations and policy implications. |
| [Codebook](docs/DECONSPIRATOR_D4.2_Codebook.docx) | Codebook v2.4.6 describing dataset v2.4.3, including field definitions, coding rules, reproduction expressions and version history. |
| [Machine-readable data dictionary](docs/data_dictionary.csv) | All 81 definitions extracted from the codebook. |
| [Registry CSVs](data/registries/) | Machine-readable exports of each workbook sheet. |
| [Reproduction scripts](scripts/) | The original D4.2 analytical scripts, together with release validation, metadata export and portal deployment commands. |

To explore locally, download the repository and open `index.html` in a modern browser. No server, API key, external libraries or visitor-data collection is required. Alternatively, run `python -m http.server 8000` from the repository root and open `http://localhost:8000`. The explorer's full dataset download is the frozen CSV; its filtered download represents only the selected primary incidents and a subset of fields.

## Coverage and unit of analysis

| Quantity | Release v2.4.3 |
| --- | ---: |
| Documentary rows | 3,131 |
| Distinct attributed incidents | 3,029 |
| Variables | 81 |
| Source documents | 534 |
| Canonical institutions in registry | 97 |
| Published source identities in registry | 108 |
| Incidents eligible for target analysis | 2,912 |
| Incidents eligible for latency analysis | 2,708 |
| Independently corroborated incidents | 30 (0.99%) |
| Broad corroboration, including joint publications | 61 (2.01%) |

Each row is a description of an incident in a source document. Several documentary rows can refer to the same incident; `event_id` links them. The representative row is identified by `is_primary = 1`. The primary row's `incident_uid` identifies the incident displayed in the explorer. Retain all rows when examining documentary corroboration.

For analysis of targets, use `analysis_include_target = 1`; for reporting delay, use `analysis_include_latency = 1`. Distinguish the published source identity from the parent institutions behind it. Multi-valued fields use semicolons; split and trim whitespace, except for the free-text `cited_sources` field. In the response and evidence fields, `None recorded` differs from an empty, unpopulated cell.

The source quotation is the evidentiary passage underlying the coded attribution. Quotation matching took place during extraction, but record-level matching outcomes were not retained. DISARM assignments are derived from the analytical labels and should not be treated as independently verified technical coding.

## Quick start in Python

Read every field as text and preserve blank cells:

```python
import pandas as pd

rows = pd.read_csv(
    "data/DCFIMIEvent_v2_4_3.csv",
    dtype=str,
    keep_default_na=False,
)
incidents = rows.loc[rows["is_primary"] == "1"]
targets = incidents.loc[incidents["analysis_include_target"] == "1"]
latency = incidents.loc[incidents["analysis_include_latency"] == "1"]

print(len(rows), len(incidents), len(targets), len(latency))
# 3131 3029 2912 2708
```

## Reproducibility

Python 3.12 is the tested environment. From the repository root:

```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install -r requirements.txt
python scripts/run_all.py
```

The command verifies the CSV's release digest, tests the portal's embedded incident view against the dataset, reproduces the original codebook checks, regenerates and compares the derived metadata files, and produces Figures 3, 5, 9, 10 and 13 and their numerical results under `outputs/`. The original scripts are retained unmodified.

For individual tasks:

```bash
python scripts/verify_release.py
python scripts/reproduce_figures.py data/DCFIMIEvent_v2_4_3.csv
python scripts/export_metadata.py
python scripts/build_site.py
```

If Node.js is installed, run `node tests/portal.test.cjs` to check the explorer's data filtering, URL state and CSV export logic independently of the browser.

The published dataset is the starting point of this reproduction package. It does not independently rebuild the institutional document corpus, execute the original LLM extraction pipeline or reconstruct earlier dataset releases; these materials were not included in the formal deliverable. The report and codebook document corpus construction and validation, and the registries preserve the release's source identifiers and corrections.

## Repository structure

```text
fimi-event-database/
├── index.html                # Explorer; embedded, frozen primary incident view
├── data/
│   ├── DCFIMIEvent_v2_4_3.csv
│   ├── DCFIMIEvent_v2_4_3_registries.xlsx
│   └── registries/           # Derived machine-readable CSV exports
├── docs/
│   ├── DECONSPIRATOR_D4.2.docx
│   ├── DECONSPIRATOR_D4.2_Codebook.docx
│   ├── data_dictionary.csv
│   └── RELEASE_PROVENANCE.md
├── scripts/                  # Original reproduction code and release tools
├── tests/                    # Node-based portal logic checks
├── .github/workflows/        # Validation and optional GitHub Pages deployment
├── CITATION.cff
├── .zenodo.json
├── LICENSE
├── NOTICE.md
├── CHANGELOG.md
├── MANIFEST.sha256
└── requirements.txt
```

## Citation

DE-CONSPIRATOR Consortium (2026). *The DE-CONSPIRATOR FIMI Attribution Event Dataset, release v2.4.3*. Deliverable D4.2, Horizon Europe Grant Agreement 101132671.

A machine-readable citation is provided in [CITATION.cff](CITATION.cff). The project identifier [10.3030/101132671](https://doi.org/10.3030/101132671) identifies the Horizon Europe project, **not a dataset DOI**. Dataset registration on Zenodo requires a separate deposit; the supplied metadata does not assert a minted dataset DOI.

## Licence, corrections and versioning

Consortium-created data, documentation, code and portal are licensed under [Creative Commons Attribution 4.0 International](LICENSE). Third-party quotations and other third-party material remain subject to their original rights; see [NOTICE.md](NOTICE.md). Cite the release and retain its attribution and interpretation qualifications.

The released CSV is unchanged from the submitted v2.4.3 deliverable. To report a possible error, open an issue identifying the primary incident UID or event ID, relevant source and page, the proposed correction and supporting evidence. Do not include private personal information in public issues. Correction records accompany the dataset in the workbook and its CSV exports; corrections should be released under an explicit new version rather than changing the frozen file silently.

The [release provenance](docs/RELEASE_PROVENANCE.md) records the origins, packaging changes and validation. The GitHub packaging is separate from any later journal-specific research release.

## Funding

Funded by the European Union under Horizon Europe Grant Agreement No. 101132671. Views and opinions expressed are those of the authors only and do not necessarily reflect those of the European Union or the European Research Executive Agency. Neither the European Union nor the granting authority can be held responsible for them.
