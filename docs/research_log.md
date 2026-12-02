# Thesis Research Progress Log

**Last consolidated:** 2026-12-01

## Project

**Title:** Waste Detection and Classification System Using Computer Vision and Deep Learning

**Research focus:**
1. Outdoor Generalization
2. Robustness to Lighting, Occlusion and Orientation

**Target objects:** plastic beverage bottles and beverage cans. Generic source classes are not assumed equivalent to these target classes.

This file consolidates the completed work recorded in the detailed reports. Dated reports remain the detailed evidence; this log is a chronological index and summary.

---

## Stage 01 — Development Environment Setup

**Status:** COMPLETED

- Python 3.11.9 and project virtual environment configured.
- PyTorch and computer-vision libraries installed.
- PyCharm configured to use the project environment.
- CUDA availability and GPU computation verified.
- GPU: NVIDIA GeForce GTX 1660 SUPER (6 GB VRAM).
- CPU: Intel Core i7-12700; RAM approximately 16 GB.
- Reusable system-check script created.

**Detailed report:** `docs/reports/01_environment_setup.md`

## Stage 02 — Preliminary Camera Test

**Status:** PRELIMINARY TECHNICAL TEST COMPLETED; FORMAL COLLECTION NOT STARTED

- OpenCV connected to webcam index 0 successfully.
- Reported default resolution: 640x480 (VGA).
- Reported frame rate: approximately 29.97 FPS.
- Requests for 640x480, 1280x720, 1920x1080, 800x600 and 1024x768 all resulted in reported 640x480.
- Camera hardware model remains unidentified.
- Reported yellow color appearance has not been investigated.
- This was a technical camera check, not formal outdoor data collection.

**Related protocol:** `docs/pilot_dataset_protocol.md` (draft; pilot collection has not started).

## Stage 03 — Preliminary YOLOv8s Baseline Experiments

**Status:** PRELIMINARY EXPERIMENTS COMPLETED

- YOLOv8s 10-epoch and 30-epoch baseline runs completed.
- Continued training from the 30-epoch best checkpoint to epoch 60; best checkpoint was epoch 57.
- AMP was disabled.
- Batch size was reduced to 4 after a CUDA/cuDNN execution failure during the continued-training attempt.

**Recorded best validation metrics:**

| Metric | Value |
|---|---:|
| Precision | 0.46326 |
| Recall | 0.29817 |
| mAP@0.5 | 0.29286 |
| mAP@0.5:0.95 | 0.21426 |

Continued training improved Precision and mAP compared with the 30-epoch baseline, while Recall remained approximately unchanged. The model is preliminary and is not deployment-ready; outdoor robustness and independent generalization have not been established.

**Detailed report:** `docs/reports/02_baseline_training_evaluation.md`  
**Recorded artifacts:** `runs/detect/experiments/baseline/`

## Stage 04 — Validation Error Analysis and Targeted Label-Conversion Audit

**Date:** 2026-11-28  
**Status:** COMPLETED WITH SCOPE LIMITATIONS

Validation error analysis:
- Analyzed predictions for all 291 validation images and generated per-image error CSVs and visual comparison sheets.
- Inspected the F1 curve; confidence 0.24725 was used for a separate confusion-matrix diagnostic.
- Official fixed-confidence confusion matrix: Bottle row [16, 2, 21], Can row [0, 12, 11], Background row [35, 32, 0].
- Visual examples suggested difficulty with dense scenes, small objects, and complex outdoor backgrounds; these are qualitative observations, not a quantified robustness test.
- The independent prediction export differed from the official confusion matrix by one prediction's class allocation; official validation results remain authoritative.

Targeted annotation and conversion audit:
- Reviewed four unmatched-prediction candidates (000038, 000034, 000041, 000047); the inspected original labels were non-target classes.
- Audited all 291 validation images: 97 target boxes matched exactly, zero missing label files, zero box discrepancies, and 441 non-target annotations excluded.
- This verifies raw-to-processed label conversion, not completeness or correctness of all original source annotations.

No retraining, dataset-label modification, or test-set evaluation was performed in these audits.

**Detailed reports:**
- `docs/reports/03_validation_error_analysis.md`
- `docs/reports/04_targeted_annotation_review.md`

## Stage 05 — LitterPicker Image-Level Split Leakage Audit

**Date:** 2026-11-28  
**Status:** COMPLETED WITH SCOPE LIMITATIONS

Dataset: `data/processed/LitterPicker_2class_v1`
- Train: 1,018 images
- Validation: 291 images
- Test: 146 images
- Total: 1,455 images

Results:
- SHA-256 exact duplicate groups: 0; no cross-split exact duplicates.
- At pHash distance <=6: one same-train near-duplicate pair and no cross-split pairs.
- At pHash distance <=8: one cross-split candidate was visually reviewed and judged a false positive (different scenes, backgrounds, and waste objects).
- No cross-split image duplication was confirmed by the methods used.

Limitations: pHash is a screening method; capture-session, source-video, photographer, and collection-location independence have not been verified. This is not proof of source-level or session-level split independence. No images were deleted or moved.

**Detailed report:** `docs/reports/05_dataset_split_leakage_audit.md`

## Stage 06 — pLitterStreet First-Stage Visual Sample Review

**Date:** 2026-11-30  
**Status:** QUALITATIVE REVIEW COMPLETED; LABEL SUITABILITY UNRESOLVED

- Reviewed 12 images from 12 candidate recording groups across six regions; 13 Bottle boxes.
- Three boxes were provisional visual matches to Clear Plastic Bottle.
- Ten were uncertain or suspicious, not confirmed incorrect.
- Source category Bottle is broader than the project target Clear Plastic Bottle.
- The small qualitative sample is not representative of all source Bottle annotations.
- No source images or annotations were modified; no automatic class conversion or training inclusion was authorized.

**Detailed report:** `docs/reports/06_plitterstreet_visual_sample_review.md`

## Stage 07 — pLitterStreet Second-Stage Visual Review

**Date:** 2026-11-30  
**Status:** QUALITATIVE REVIEW COMPLETED; ADJUDICATION AND BOX QA PENDING

- Reviewed 21 additional images (sample_13 through sample_33) from candidate groups, using seed 2027 and excluding previous-stage groups.
- Results included conflicting assessments, uncertain objects, provisional exclusions, and provisional class accepts requiring further checks.
- sample_13 remains disputed; sample_16 requires bounding-box verification; sample_26 has a reported incomplete box.
- An AI-assisted ACCEPT decision is provisional, not authoritative ground truth or automatic training authorization.
- Uncertain/conflicting examples remain excluded from positive training labels.
- Do not infer quality across all 1,496 Bottle-positive images from this small sample.
- Source images and annotations were not modified.

**Detailed report:** `docs/reports/07_plitterstreet_second_stage_visual_review.md`

## pLitterStreet Candidate Recording-Group / Split Analysis

**Status:** PRELIMINARY; REPRODUCIBILITY AND COUNT RECONCILIATION REQUIRED

Previously recorded analysis of the official pLitterStreet split annotations:
- Total images: 13,064 (train 9,798; validation 1,960; test 1,306).
- Filename/path-derived candidate grouping was used because explicit video_id, recording_id, or camera_id fields were not found in the inspected image records.
- One revised result reported 375 candidate groups (train 340, validation 183, test 167); 196 groups appeared in at least two splits, including 119 appearing in all three.
- An earlier result reported 373 groups (train 338, validation 183, test 167). The two-group discrepancy has not been explained.
- Filename-pattern checks were internally consistent for inspected regional patterns, but they do not establish authoritative recording identity.
- Candidate groups must not be described as verified recording sessions. The current official split has not been proven recording-independent.

**Decision:** preserve both historical outputs until the exact grouping implementation and inputs are reproduced and the discrepancy is resolved. Do not change official splits or use these candidate groups as definitive provenance.

## Current Research State and Next Work

**Completed:** environment setup, preliminary camera test, preliminary baseline training, validation error analysis, targeted validation label-conversion audit, LitterPicker image-level duplicate audit, and two pLitterStreet qualitative visual-review rounds.

**Not completed / unresolved:**
1. Identify the camera model and investigate the yellow color issue.
2. Begin formal outdoor pilot image collection under a finalized acquisition protocol.
3. Reconcile and reproduce the pLitterStreet candidate-group audit; verify authoritative recording/session metadata if available.
4. Define operational target-class inclusion/exclusion criteria and adjudicate uncertain/conflicting samples, including bounding-box QA.
5. Establish a defensible group-independent evaluation protocol before claiming outdoor generalization.
6. Only after dataset and evaluation gates are met, design controlled follow-up model experiments.

**Do not proceed yet with:** automatic source-label conversion, dataset merging, split reassignment, training on uncertain samples, test-set experimentation, or deployment claims.

## Data Integrity / Change Record

The audits above were recorded as read-only analyses unless a report explicitly states otherwise. Preserve raw datasets, source annotations, official split files, and existing model weights. Any future correction must be versioned and documented; historical counts and results must not be silently overwritten.

## pLitterStreet Candidate-Group Count Reconciliation — 2026-12-01

**Status:** HISTORICAL COUNT DISCREPANCY REPRODUCED; SOURCE-RECORDING IDENTITY UNVERIFIED

A read-only calculation against the official Train, Validation, and Test annotation JSON files reproduced both historical totals:

- **373 groups** when the two Mekong filenames that do not match the provisional `ATT<number>_` pattern are excluded.
- **375 groups** when each unmatched filename is assigned its own filename-specific singleton candidate group.

The two unmatched filenames are `15827077730558065475701396371366.jpg` and `15815000845138764992574294229303.jpg`; both occur in Train only. Mekong contains 417 images in the combined annotation file: 415 ATT-prefixed and two unmatched.

Under the 373 policy, split group counts are Train 338, Validation 183, Test 167. Under the 375 policy, they are Train 340, Validation 183, Test 167. The difference is exactly two Train-only groups. All other membership categories are unchanged; 196 groups occur in multiple splits, including 119 in all three.

**Reporting convention:** retain 375 as the inclusive path/filename-derived candidate-group count, explicitly flagging the two unmatched images as singleton groups with unverified provenance. Preserve 373 as the exclude-unmatched alternative for historical comparison. Neither policy proves that the two images came from separate recordings.

These are candidate groups, not verified video or recording IDs. The overlap remains a potential group-leakage concern, not confirmed video-level leakage. Official split assignments, source annotations, images, and test set were not modified.

**Detailed reproducibility report:** `docs/reports/10_plitterstreet_candidate_group_reconciliation.md`


## pLitterStreet Candidate-Group Reproduction Script ? 2026-12-01

The historical 373/375 candidate-group totals were reproduced from the official Train, Validation, and Test annotation JSON files using `scripts/reproduce_plitterstreet_candidate_groups.py`. The two policies differ only in whether the two unmatched Mekong filenames are excluded or assigned filename-specific singleton candidate groups. Both are Train-only; both policies produce 196 multi-split candidate groups, including 119 present in all three splits.

Regression checks passed for the expected totals, exact unmatched filenames, and zero unresolved paths. Generated outputs are retained under `reports/plitterstreet_candidate_group_reproduction/`.

**Limitation:** matching aggregate totals does not prove per-image group assignments or authoritative recording identity. These remain path/filename-derived candidate groups, and multi-split overlap is a potential leakage concern rather than confirmed recording-level leakage. No source data, annotations, official splits, or weights were modified.

**Detailed report:** `docs/reports/11_plitterstreet_candidate_group_reproduction.md`

## Stage 08 — LitterPicker v8 Two-Class Candidate Audit and Visual Review

**Date:** 2026-12-02  
**Status:** CANDIDATE DATASET CONSTRUCTED; STRUCTURAL AUDIT PASSED; VISUAL REVIEW PARTIAL; TRAINING NOT STARTED

This is a separate LitterPicker v8 export with 1,457 images (Train 1,018 / Validation 292 / Test 147). It must not be conflated with the earlier Stage 05 1,455-image snapshot (1,018 / 291 / 146).

The source mapping is class 2 Clear Plastic Bottle and class 5 Drink Can. Source class 6 Glass Bottle is excluded. The source class Clear Plastic Bottle is narrower than all plastic beverage bottles.

The complete source annotation audit counted 269 Clear Plastic Bottle boxes and 213 Drink Can boxes. No missing label files, malformed YOLO rows, or invalid normalized boxes were found; one Train label file was empty.

A label-filtered subset was created, excluding images with annotated non-target classes and empty labels while preserving source split assignments. The candidate contains 159 images and 203 boxes (Train 105/137, Validation 35/44, Test 19/22). New class IDs are 0 clear_plastic_bottle and 1 drink_can. The candidate passed a structural audit: 159 image hashes matched source files; class IDs, boxes, YAML paths, and split counts matched; no errors were reported. This filter does not establish absence of unannotated objects.

Visual review:
- Batch 01: 29 images / 45 boxes; user confirmed all images visually acceptable. Different object orientations were not treated as defects.
- Batch 02: 30 images / 34 boxes; 13 accepted images and 17 HOLD images. Split counts: Train 4 accepted/6 HOLD, Validation 3/7, Test 6/4.
- Master register: 42 accepted images / 59 boxes; 17 HOLD images / 20 boxes; 100 unreviewed images / 124 boxes.

The candidate YOLO directory still contains all 159 label-filtered images. The visual-review ledger has not yet been applied to create a smaller accepted-only derivative. Do not train on HOLD or unreviewed images. The Test accepted subset is small and must not be used to support strong generalization claims.

YOLOv8n GPU preflight succeeded on one image (CUDA 12.6, GTX 1660 SUPER 6 GB, imgsz 640); detection count was zero. This was not training or evaluation. The 640-versus-960 comparison remains planned, not completed.

**Detailed report:** docs/reports/12_litterpicker_v8_two_class_candidate_audit.md

