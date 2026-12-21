# DS1 research results
Status: aggregate-only handoff; scientific and publication review pending. No retraining or independent replication.

## LOSO baseline — public DS1

The source report describes leave-one-subject-out evaluation across 20 participants, train-derived global calibration for each held-out participant, seed 42, and no inner model selection. Values below are means of subject-level window metrics before voting, not pooled accuracy or online performance.

| Model | Accuracy (%) | Macro-F1 (%) |
|---|---:|---:|
| LDA | 65.22 | 60.98 |
| KNN | 62.79 | 60.61 |
| RF | 66.43 | 62.57 |
| MLP | 64.85 | 61.55 |
| SVM | 63.69 | 60.67 |

During the local handoff the five means were recalculated from the source per-subject rows and matched the source summary to CSV rounding precision. Detailed rows are intentionally not included here.

## Step 0b — exploratory calibration comparison

The source experiment log records an uncommitted code change at run time. On 16 development subjects, oracle versus global calibration increased mean accuracy across LDA, MLP and SVM by 3.05 percentage points. The source verdict is borderline, not a pass. Oracle calibration is diagnostic, not an unseen-user baseline; the earlier 20-subject analysis is not an untouched holdout.

Keep Pi replay, trial-split results and LOSO separate. None validates online MyoWare acquisition. No DS1 model is approved for deployment.

## Future runs

Add one section per run using [RUN_TEMPLATE.md](RUN_TEMPLATE.md); keep original results and record corrections separately. Do not modify shared decisions until evidence is reviewed.
