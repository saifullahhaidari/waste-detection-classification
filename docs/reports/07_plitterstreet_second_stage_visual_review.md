# Stage 07 — pLitterStreet Second-Stage Visual Review

**Date:** 2026-11-30
**Project:** RobotWasteDataset_v1
**Source:** pLitterStreet — 10-class annotations
**Source category:** Bottle (category ID: 6)
**Target class:** Clear Plastic Bottle

## 1. Purpose

This report documents the second-stage visual review of 21 Bottle-positive images selected from distinct recording groups.

The purpose was to assess whether the source category Bottle can reliably be mapped to the target class Clear Plastic Bottle.

## 2. Sampling

- Selected images: 21
- Sample IDs: sample_13.jpg through sample_33.jpg
- Sampling seed: 2027
- Sampling unit: recording group
- Regions represented: Chiangrai, Hanwella, Mawanella, Rangsit, Taladthai and Ubon
- Previous-stage recording groups were excluded from this selection.
- Images were retrieved individually from the remote Zenodo ZIP archive.
- Original source images and annotations were not modified.

## 3. Visual review results

The following records summarize external AI-assisted assessments. They are preliminary review decisions, not authoritative ground truth.

| Image | Recording group | Assessment | Current disposition |
|---|---|---|---|
| sample_13.jpg | Chiangrai_2021/GH010116 | Conflicting: REJECT / ACCEPT | UNCERTAIN — adjudication required |
| sample_14.jpg | Chiangrai_2021/GH040111 | Conflicting: UNCERTAIN / ACCEPT; opacity questioned | UNCERTAIN |
| sample_15.jpg | Chiangrai_2021/GH020119 | Conflicting: UNCERTAIN / REJECT as glass | RECHECK — likely exclusion |
| sample_16.jpg | Chiangrai_2021/GH010103 | ACCEPT, but box assessment differs | ACCEPT class provisionally; verify box |
| sample_17.jpg | Hanwella_2022/GX010111 | REJECT — suspected flexible packaging | Exclude from target class provisionally |
| sample_18.jpg | Hanwella_2022/GX010109 | ACCEPT — suspected plastic bottle | ACCEPT provisionally; verify transparency and box |
| sample_19.jpg | Hanwella_2022/GX010112 | UNCERTAIN | Do not use as positive |
| sample_20.jpg | Hanwella_2022/GX010106 | UNCERTAIN | Recheck if needed |
| sample_21.jpg | Mawanella_2022/GX010144 | UNCERTAIN | Do not use as positive |
| sample_22.jpg | Mawanella_2022/GX020140 | UNCERTAIN | Do not use as positive |
| sample_23.jpg | Mawanella_2022/GX060155 | UNCERTAIN | Recheck if needed |
| sample_24.jpg | Mawanella_2022/GX040149 | UNCERTAIN | Do not use as positive |
| sample_25.jpg | Rangsit_2021/GX244613 | UNCERTAIN | Do not use as positive |
| sample_26.jpg | Rangsit_2021/GX144613 | ACCEPT, box reported incomplete | ACCEPT class provisionally; correct box |
| sample_27.jpg | Rangsit_2021/GX124614 | UNCERTAIN | Do not use as positive |
| sample_28.jpg | Rangsit_2021/GX094614 | UNCERTAIN | Recheck raw image |
| sample_29.jpg | Taladthai_2021/GX024429 | UNCERTAIN | Do not use as positive |
| sample_30.jpg | Taladthai_2021/GX064430 | UNCERTAIN | Do not use as positive |
| sample_31.jpg | Taladthai_2021/GX024430 | UNCERTAIN | Do not use as positive |
| sample_32.jpg | Taladthai_2021/GX014429 | UNCERTAIN | Do not use as positive |
| sample_33.jpg | Ubon_2022/GH010237 | UNCERTAIN | Do not use as positive |

## 4. Important disagreements

The assessments for sample_13 through sample_16 differ between reviewers.

- sample_13: one assessment considered the object stone or unidentified waste; another considered it a compressed plastic bottle.
- sample_14: one assessment was uncertain; another accepted a compressed but opaque bottle.
- sample_15: one assessment was uncertain; another identified a glass bottle.
- sample_16: both assessments accepted the bottle identity, but disagreed about bounding-box completeness.

These disagreements must remain visible in the audit record. They must not be silently resolved by selecting one reviewer's conclusion.

## 5. Annotation policy

Class identity, material, transparency, bounding-box quality, visibility and robot pickup relevance are separate assessment dimensions.

An ACCEPT decision from an AI reviewer is provisional and does not automatically authorize training inclusion.

In particular:

- An opaque plastic bottle is not automatically a Clear Plastic Bottle.
- A glass bottle must not be mapped to the target class.
- An incomplete bounding box requires correction before training.
- An uncertain object must not be converted into a positive target annotation.
- Difficult pickup conditions do not by themselves make a correct visual class annotation incorrect.

## 6. Dataset decision

- Retain all source images and annotations.
- Do not delete any source data based on this preliminary review.
- Keep uncertain and disputed samples outside the provisional positive training set.
- Preserve the original Bottle label and source annotation information.
- Require manual adjudication for disputed cases and bounding-box correction where necessary.
- Do not infer the quality of all 1,496 Bottle-positive images from this 21-image sample.

## 7. Limitations

This is a small, qualitative, AI-assisted visual sample. It is not a statistically representative estimate of annotation precision.

The assessments do not establish:
- completeness of the source annotations;
- full material verification for every object;
- suitability for physical robot pickup;
- independent human expert agreement;
- final train, validation and test split suitability.

## 8. Reproducibility

- Annotation source: `data/raw/pLitterStreet/extracted/annotations/10_class_splits/annotations_all.json`
- Sampling script: `scripts/extract_plitterstreet_bottle_sample_stage2.py`
- Output directory: `data/processed/plitterstreet_bottle_sample_stage2/`
- Contact sheet: `stage2_contact_sheet.jpg`
- Manifest: `stage2_manifest.json`
- Previous sample manifest: `data/processed/plitterstreet_bottle_sample_grouped/sample_manifest.json`
- Previous visual review: `docs/reports/06_plitterstreet_visual_sample_review.md`
