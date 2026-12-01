# Waste Detection and Classification System Using Computer Vision and Deep Learning

## Thesis Title

**English:** Waste Detection and Classification System Using Computer Vision and Deep Learning

**Indonesian:** Sistem Deteksi dan Klasifikasi Sampah Menggunakan Computer Vision dan Deep Learning

## Research Focus

1. Outdoor Generalization
2. Robustness to Lighting, Occlusion and Orientation

## Target Objects

- Plastic beverage bottles
- Beverage cans

The research target is narrower than generic source-dataset categories such as `Bottle`, `Plastic`, or `Metal`. Class mapping requires explicit criteria and visual verification.

## Project Purpose

This repository contains scripts, documentation, experiment configurations, research records, and results associated with the thesis research. The study evaluates waste-detection models under outdoor environmental variations and challenging object conditions, with eventual relevance to an existing robot platform.

## Project Structure

- `data/` - Dataset storage and processing
- `scripts/` - Python scripts
- `models/` - Model-related files
- `experiments/` - Experiment configurations and records
- `results/` - Evaluation results
- `docs/` - Research documentation and reports
- `logs/` - Execution logs

## Research Documentation

- Progress history: [`docs/research_log.md`](docs/research_log.md)
- Pilot acquisition protocol: [`docs/pilot_dataset_protocol.md`](docs/pilot_dataset_protocol.md)
- Detailed stage reports: [`docs/reports/`](docs/reports/)

The progress log and dated reports are the primary records of completed work. This README is only a concise project index and status summary; it is not the sole source of project history.

## Current Research Status (as of 2026-12-01)

| Work area | Status | Evidence / limitation |
|---|---|---|
| Stage 01 — Environment and GPU verification | Completed | Detailed report 01 |
| Stage 02 — Preliminary camera test | Preliminary technical test completed | OpenCV camera index 0; reported 640x480 at ~29.97 FPS. Camera model and yellow color issue remain unresolved. This was not formal image collection. |
| Stage 03 — YOLOv8s baseline | Preliminary experiments completed | Detailed report 02 and validation metrics in the research log. Not deployment-ready. |
| Stage 04 — Validation error and label-conversion review | Completed within stated scope | Reports 03 and 04. Conversion integrity does not prove completeness of source annotations. |
| Stage 05 — LitterPicker image-level split audit | Completed within stated scope | Report 05 found no confirmed cross-split exact duplicates or pHash<=6 matches; capture-session independence remains unverified. |
| Stage 06–07 — pLitterStreet Bottle visual review | Two qualitative review rounds completed | Reports 06 and 07. Reviews are provisional and not representative of all Bottle annotations; uncertain/disputed cases are not training positives. |
| pLitterStreet candidate recording-group analysis | Preliminary; reconciliation required | Path/filename-derived groups are proxies, not authoritative recording IDs. Historical outputs disagree (373 vs 375 groups); do not treat either as final until reproduced and reconciled. |
| Formal outdoor pilot image collection | Not started | The pilot protocol remains a draft. |
| Recording-independent evaluation and deployment validation | Not established | Requires verified group/session provenance and a pre-specified evaluation protocol. |

## Baseline Reference

The preliminary YOLOv8s validation result recorded in the research log is:

- Precision: 0.46326
- Recall: 0.29817
- mAP@0.5: 0.29286
- mAP@0.5:0.95: 0.21426

These are validation metrics for the preliminary baseline. They do not demonstrate outdoor robustness, recording-independent generalization, or deployment readiness.

## Data and Evaluation Safeguards

- Preserve raw datasets, official source annotations, and official split assignments.
- Do not equate generic source classes with the narrower project target classes without documented criteria and visual adjudication.
- Keep uncertain, conflicting, and bounding-box-QA-pending examples out of positive training labels.
- Treat path/filename-derived recording groups as provisional until authoritative source metadata is verified.
- Do not claim split independence at capture-session or source-video level without evidence.
- Keep the official test set reserved until the evaluation protocol is fixed.

## Reproducibility

Record software versions, dataset versions, split manifests, experiment configurations, random seeds, commands, and outputs in the research log and detailed reports. Preserve historical results when later audits correct or refine earlier analyses; explain discrepancies rather than silently replacing them.
