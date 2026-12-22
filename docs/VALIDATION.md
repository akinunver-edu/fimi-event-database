# Packaging validation

Checks executed during the 22 December 2026 GitHub packaging:

| Check | Result |
| --- | --- |
| Original release CSV SHA-256 | Matched codebook and portal metadata |
| Structure | 3,131 rows, 81 fields, 3,029 event clusters, one primary row per cluster |
| Source documents | 534 identifiers |
| Registry exports | 97 institutions, 108 source identities, 534 documents, 212 aliases and 47 correction-register entries |
| Portal embedded dataset | Exactly unchanged from final submission HTML; every primary incident identifier, title, description excerpt and source quotation matches the CSV |
| Original D4.2 checks | All 38 passed |
| Figure reproduction | Figures 3, 5, 9, 10 and 13 regenerated, and numerical JSON produced |
| Metadata reproduction | All exported registry CSVs and data dictionary compare byte-for-byte |
| Portal JavaScript | Node syntax and logic tests passed (actor, corroboration and search filters; reset; URL state; CSV export) |
| Static portal links | All repository-relative downloads resolved |

The local environment lacked a functional Chromium executable, so end-to-end browser rendering was not verified. The original portal's embedded data and interaction implementation are preserved; the Node test checks functional logic without a browser. The package retains the original frozen dataset and makes no new claim of independent source validation.
