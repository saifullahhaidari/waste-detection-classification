# Safe Next-Phase Readiness and Work Plan

**Prepared:** 2026-12-01  
**Repository:** `saifullahhaidari/waste-detection-classification`  
**Base branch:** `main`  
**Working branch:** `docs/safe-next-phase-readiness`

## Purpose

Define a conservative, reproducible path from the current preliminary experiments and dataset audits toward a defensible outdoor-generalization evaluation. This document is a planning record; it does not authorize dataset edits, relabeling, model training, or deployment.

## Verified repository-level observations

- The README identifies the research axes as outdoor generalization and robustness to lighting, occlusion, and orientation.
- The README's current-status section still lists Stage 02 (camera verification and preliminary acquisition planning) as pending.
- The research progress log already records the camera test, preliminary YOLOv8s experiments, validation error analysis, and targeted annotation/label-conversion audit. Therefore, the README status is stale relative to the research log.
- The recorded preliminary YOLOv8s validation metrics are Precision 0.46326, Recall 0.29817, mAP@0.5 0.29286, and mAP@0.5:0.95 0.21426. These are preliminary validation results, not evidence of deployment readiness or outdoor generalization.
- Existing audit records describe unresolved limits in dataset recording-session independence and source-label suitability. Filename/path-derived groups are candidate groups, not authoritative recording identities.
- Visual sample assessments of pLitterStreet Bottle annotations are provisional. A provisional visual match is not, by itself, authorization to convert a source class into the project's Clear Plastic Bottle target.

## Safety constraints

1. Preserve all raw datasets, official split files, source annotations, and existing model weights.
2. Do not move images between train/validation/test or merge datasets as part of this phase.
3. Do not convert generic Bottle, Plastic, or Metal labels into project target classes without an explicit, documented class-definition and adjudication rule.
4. Keep uncertain, conflicting, and bounding-box-QA-pending visual samples out of positive training labels.
5. Keep the official test split untouched until the evaluation protocol and group-independence limitations are resolved.
6. Treat candidate recording groups as provisional unless confirmed by authoritative source metadata or a defensible mapping.
7. Do not describe the current baseline as deployment-ready or as demonstrating outdoor robustness.

## Recommended sequence

### 1. Reconcile project status documentation

Update the README only after cross-checking the existing stage reports. Make its stage labels consistent with the research log and distinguish completed preliminary tests from formal data collection. Do not silently rewrite historical results.

### 2. Establish one reproducible pLitterStreet grouping audit

Use one documented grouping implementation and one input source of truth. Re-run it against the official train/validation/test annotation files, save the exact grouping rules and output, and verify that reported totals reconcile. Preserve the earlier 373-group and revised 375-group outputs as historical results until the two additional train-only groups are explained; do not select either count by assumption.

### 3. Resolve target-label suitability before dataset integration

Write operational visual definitions for Clear Plastic Bottle and Drink Can, including exclusions and bounding-box requirements. Adjudicate uncertain/conflicting samples and record reviewer, rationale, and box-QA outcome. Do not infer dataset-wide class quality from the small reviewed sample.

### 4. Define a defensible evaluation protocol

Separate image-level split integrity from recording/session independence. Seek authoritative video/recording identifiers or source-provider documentation. If unavailable, state the limitation and design the strongest evaluation supported by verified metadata; do not claim recording-independent generalization.

### 5. Only then plan controlled experiments

Freeze the dataset version and split manifest before training. Keep the existing baseline as a reference. Change one experimental factor at a time, record configuration and seeds, and reserve the official test set for the final pre-specified evaluation.

## Immediate next action

The next technical task should be the reproducible grouping-audit reconciliation (Step 2), because the current candidate-group counts disagree and this uncertainty directly affects claims about split leakage. It should be run read-only against the official archive/annotation files. No dataset or model changes are needed to perform it.

## Current decision

**Proceed:** documentation reconciliation and read-only audit reproducibility work.  
**Hold:** relabeling, dataset merging, split changes, additional training, test-set experimentation, and deployment claims.

## Scope and access note

This record was added on a separate documentation branch. It does not change the local working directory on the user's computer. The local project folder and any uncommitted local changes were not inspected or modified.
