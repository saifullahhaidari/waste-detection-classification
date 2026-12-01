# Source Report Bundle Reconciliation

**Date:** 2026-12-01  
**Repository:** `saifullahhaidari/waste-detection-classification`  
**Working branch:** `docs/safe-next-phase-readiness`

## Purpose

Compare the locally supplied report archive, consolidated review bundle, and updated research log against the documentation already present on the working GitHub branch. The purpose is to identify complementary information, preserve source evidence, and avoid replacing complete reports with duplicated or degraded copies.

## Sources inspected

1. `Reports.zip`: contains the seven detailed reports:
   - `01_environment_setup.md`
   - `02_baseline_training_evaluation.md`
   - `03_validation_error_analysis.md`
   - `04_targeted_annotation_review.md`
   - `05_dataset_split_leakage_audit.md`
   - `06_plitterstreet_visual_sample_review.md`
   - `07_plitterstreet_second_stage_visual_review.md`
2. `reports_review_bundle.md`: a consolidated repetition of the seven reports, with additional repeated sections. The supplied text contains formatting/encoding artifacts (including escaped Markdown markers and mojibake); it is not a safer replacement for the individual source reports.
3. `docs/research_log_updated_2026-12-01.md`: a progress summary containing the preliminary camera test, baseline and validation audit summaries, visual-review summaries, candidate-group audit summary, and next research priorities.
4. Existing branch documents inspected:
   - `docs/research_log.md`
   - `README.md`
   - `docs/pilot_dataset_protocol.md`
   - `docs/reports/08_safe_next_phase_readiness.md`

## Reconciliation findings

### Detailed reports 01–07

The seven reports in `Reports.zip` are the detailed records for their respective stages. Their substantive findings are already represented in the branch's research log and README, while the detailed report files remain the appropriate locations for full methods, tables, sample-level assessments, limitations, and reproducibility references.

The consolidated review bundle repeats these reports and should be retained as a review artifact if desired, but should not overwrite the individual reports.

### Camera test

The updated local research log adds useful Stage 02 detail: camera index 0 connected successfully; reported resolution remained 640x480 for all tested requests; reported frame rate was approximately 29.97 FPS; camera model and yellow color appearance remain unresolved; formal outdoor collection has not started.

These details are retained in the branch research log and README. The pilot protocol also correctly states that the protocol is a draft and formal collection has not started.

### pLitterStreet candidate-group audit

The local updated log reports 375 candidate groups (train 340, validation 183, test 167), but does not include the earlier 373-group result. The existing branch research log and README preserve both historical results:
- Earlier result: 373 groups (train 338, validation 183, test 167).
- Revised result: 375 groups (train 340, validation 183, test 167).

The discrepancy of two train-only candidate groups remains unresolved. The grouping is inferred from paths/filename patterns, not verified recording IDs. The two totals must not be collapsed into a single asserted result until the audit is reproduced against the official split inputs and the difference is explained.

### Scope and safeguards

The branch documentation preserves the following distinctions:
- Image-level duplicate screening is not proof of capture-session independence.
- A generic source `Bottle` category is not automatically equivalent to `Clear Plastic Bottle`.
- AI-assisted provisional visual acceptance is not final ground truth or training authorization.
- Uncertain, conflicting, and bounding-box-QA-pending samples remain outside positive training labels.
- The official test split, raw datasets, source annotations, and model weights remain protected.
- Preliminary validation metrics do not demonstrate outdoor robustness or deployment readiness.

## Decision

No existing detailed stage report should be replaced by `reports_review_bundle.md`. The branch's current `docs/research_log.md` and `README.md` already retain the complementary camera-test information and the unresolved 373-versus-375 group-count discrepancy. The local log's 375-only statement is therefore treated as an incomplete summary, not as evidence that the earlier result should be discarded.

The supplied consolidated bundle is not copied into the repository as a new source of truth. Its useful information is already represented in the branch documentation, and its formatting/encoding artifacts make it unsuitable as a canonical report.

## Remaining technical action

Reproduce the pLitterStreet candidate-group audit using one documented implementation and the official train/validation/test annotation inputs. Save the exact grouping rules and memberships, compare the two historical outputs, and explain the two additional train-only groups. Until then, retain both counts as historical results and do not modify official split assignments.

## Change scope

This reconciliation is documentation-only. It does not modify datasets, annotations, splits, model weights, or training outputs.
