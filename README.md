# sEMG Hand Gesture Recognition

Graduation thesis • 2-member research team • [Đề cương báo cáo tiến độ cuối kỳ v2.1](docs/DE_CUONG_BAO_CAO_CUOI_KY_v2.1.md)

**Báo cáo tiến độ cuối kỳ:** [Bản Word](docs/BAO_CAO_CUOI_KY.docx) · [Bản Markdown hợp nhất](docs/BAO_CAO_CUOI_KY.md)

**Bản nguồn:** [Chương 1–3](docs/BAO_CAO_CUOI_KY_CHUONG_1_3.md) · [Chương 4–6](docs/BAO_CAO_CUOI_KY_CHUONG_4_6.md) · [Chương 7](docs/BAO_CAO_CUOI_KY_CHUONG_7.md) · [Chương 8–10 và tài liệu tham khảo](docs/BAO_CAO_CUOI_KY_CHUONG_8_10.md)

Mục tiêu: nhận dạng cử chỉ tay bằng 3 MyoWare 2.0, Arduino UNO R3 và Raspberry Pi 4; đánh giá recognition, reliability và edge deployment. Public-dataset experiments không thay thế xác minh phần cứng hoặc nghiên cứu trên người.

## Start here

| Workstream | Entry point | Status |
|---|---|---|
| Ozdemir 4CH | [W01–W06](research/Ozdemir/) | Research reference; review pending |
| DS1 | [Workspace](research/DS1/) | LOSO 20 người; bước 0b trên 16 người, chưa kết luận |
| Literature | [LR v2.2 Pass14](paper/literature/LR_v2.2/PASS14_HANDOFF.md) | Chưa hoàn tất tìm kiếm và sàng lọc độc lập |
| DS2 3CH | [Results](research/DS2/DS2_RESEARCH_RESULTS.md) | v1.0–v1.5 technical complete; review pending |
| MyoWare | [Hardware](hardware/) | W07 bench-only; human acquisition NO-GO |
| Management | [W07 tracker](project_management/sEMG_Project_Management_16Week_2Members.xlsx) | Proposed plan |
| Shared decisions | [Decisions](docs/RESEARCH_DECISIONS.md) · [Results log](docs/RESULTS_LOG.md) | v1.1 / v1.6 |

## Repository map

- `research/`: dataset-specific notebooks, reports, run evidence; keep Ozdemir, DS1, DS2 independent.
- `docs/`: [context](docs/PROJECT_CONTEXT.md), [protocol](docs/EXPERIMENT_PROTOCOL.md), shared decisions, results, literature and planning guides.
- `project_management/`: current tracker and archived versions.
- `hardware/`, `src/`, `configs/`, `tests/`: reserved for acquisition and deployment; DS1 code and tests live under [DS1](research/DS1/).
- `experiments/`: future MyoWare run manifests and approved non-sensitive summaries.
- `paper/`: manuscript and figures; `software/`: original starter package.
- `data/`, `models/`: local storage placeholders; do not commit raw data or model exports by default.

## Research status

DS2: 2,832 verified trials, 385 actual fits; nested BA 41.93% vs A00 39.87%, FWR 12.03% vs 6.52%. 6/7 guardrails; retain A00 as research reference. No production-ready claim. Ozdemir retains 4CH reference. [DS1 aggregate results](research/DS1/DS1_RESEARCH_RESULTS.md) await review. No independent confirmation or approved human MyoWare acquisition recorded.

## Collaborate

See [CONTRIBUTING.md](CONTRIBUTING.md), [artifact registry](research/ARTIFACT_REGISTRY.md) and [agent instructions](AGENTS.md). Install Git LFS before pulling. Branch per task, PR review, one editor for each Excel version. Keep run IDs and checksums. Never force-push shared main.

**Public repository:** no participant recordings, consent forms, identifiers, credentials, or restricted material. Verify source licenses before publishing artifacts. See [data policy](data/README.md). Do not assume pseudonymized data is anonymous.

Historical initial documentation is preserved in [docs/archive](docs/archive/). No new experiment was run during this reorganization.
