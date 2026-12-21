# DS1 — member handoff workspace

Status: aggregate-only handoff prepared; privacy, license and scientific review pending. [Results](DS1_RESEARCH_RESULTS.md) summarize member B's work without participant-level rows or raw data. The complete snapshot remains on the local `research/ds1-sync` branch and is not part of this branch's history; do not push it without a separate privacy review.

Source repository: `myoware_hand_gesture`, commit `f90b8feebfad640c4c6ed36ec3257040aeff4d5d`. This identifies the imported source snapshot, not necessarily the code revision used for each experiment. DS1 source: https://www.kaggle.com/datasets/cinthyazuniga/ds1-emg-signals-average; paper: https://doi.org/10.3390/data10120194. Confirm dataset version and rights before publication.

| Folder | Purpose |
|---|---|
| notebooks/ | Versioned source and reviewed executed notebooks |
| configs/ | Frozen configuration, dependency versions and splits |
| audits/ | Source inventory, schema and label/subject provenance |
| results/ | Metric CSVs, approved figures, run manifests |
| reports/ | Word/PPT/PDF and research summary |

Use [RUN_TEMPLATE.md](RUN_TEMPLATE.md) for future runs. This branch does not contain the source notebooks, code, detailed results or artifacts needed to reproduce DS1. Follow [team sync instructions](../../CONTRIBUTING.md). Keep DS1 labels, sampling rates and cohorts independent of DS2.
