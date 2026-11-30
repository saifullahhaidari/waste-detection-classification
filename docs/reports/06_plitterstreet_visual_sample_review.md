# Stage 06 — pLitterStreet Visual Sample Review

**Date:** 2026-11-30  
**Project:** RobotWasteDataset_v1  
**Source:** pLitterStreet — 10-class annotations  
**Annotation category reviewed:** `Bottle` (category ID: 6)  
**Target project class:** `Clear Plastic Bottle`

## 1. Purpose

This review evaluates a small visual sample of pLitterStreet images annotated as `Bottle`, to determine whether the visible objects are compatible with the project's target class, `Clear Plastic Bottle`.

The source category `Bottle` is broader than the target project class. Therefore, the two labels must not be treated as equivalent without visual verification.

## 2. Sampling procedure

- 12 images were selected from 12 distinct recording groups.
- The sample covered six regions: Chiangrai, Hanwella, Mawanella, Rangsit, Taladthai, and Ubon.
- Up to two recording groups were selected per region.
- A fixed random seed (2026) was used.
- Original images were retrieved individually from the remote Zenodo ZIP archive.
- Source annotations were rendered as red bounding boxes.
- The original source images and annotations were not modified.

The sample is a preliminary qualitative review, not a statistically representative estimate of the full dataset's label quality.

## 3. Visual review

The sample contains 12 images and 13 annotated bounding boxes.

| Sample | Region / recording group | Bottle boxes | Visual assessment |
|---|---|---:|---|
| sample_01.jpg | Chiangrai_2021/GH120132 | 1 | Uncertain — target is very small and distant |
| sample_02.jpg | Chiangrai_2021/GH020122 | 1 | Uncertain — dark/creased object; bottle shape not clear |
| sample_03.jpg | Hanwella_2022/GX010103 | 2 | Suspicious — objects appear more like flat or flexible packaging; bottle identity is not established |
| sample_04.jpg | Hanwella_2022/GX010113 | 1 | Provisional match — transparent plastic bottle with blue label |
| sample_05.jpg | Mawanella_2022/GX030150 | 1 | Provisional match — crushed transparent plastic bottle with red label |
| sample_06.jpg | Mawanella_2022/GX010145 | 1 | Provisional match — transparent plastic bottle with purple label |
| sample_07.jpg | Rangsit_2021/GX064613 | 1 | Uncertain — target is small and not clearly identifiable |
| sample_08.jpg | Rangsit_2021/GX104613 | 1 | Uncertain — small blue object; bottle identity is not sufficiently clear |
| sample_09.jpg | Taladthai_2021/GX054429 | 1 | Uncertain — very small target in a dark/vegetated area |
| sample_10.jpg | Taladthai_2021/GX014430 | 1 | Uncertain — very small target near the curb |
| sample_11.jpg | Ubon_2022/GH010241 | 1 | Uncertain — small, flat, light-colored target near the image edge |
| sample_12.jpg | Ubon_2022/GH010235 | 1 | Uncertain — small gray object; material and shape are unclear |

## 4. Summary

| Assessment | Bounding boxes |
|---|---:|
| Provisional visual match to Clear Plastic Bottle | 3 |
| Uncertain or suspicious | 10 |
| Total reviewed | 13 |

The three provisional matches are sample_04, sample_05, and sample_06.

The remaining ten annotations are not confirmed as incorrect. They remain unresolved because the visible evidence is insufficient to confidently establish that the objects are clear plastic bottles.

## 5. Interpretation and limitations

1. The source category `Bottle` does not explicitly distinguish clear plastic bottles from other bottle materials or types.
2. Several targets are very small, distant, partially obscured, or visually ambiguous.
3. The sample contains only 12 images and cannot establish the overall proportion of usable annotations in pLitterStreet.
4. This review does not establish the completeness of the original annotations.
5. The sample does not establish suitability for robot grasping or successful physical pickup.
6. The review is based on visual inspection of the provided full-resolution images and their displayed bounding boxes.

## 6. Dataset decision

- Retain pLitterStreet as a candidate supplementary outdoor image source.
- Treat sample_04, sample_05, and sample_06 as provisional positive examples for the target class.
- Keep the other ten annotations unresolved pending further review.
- Do not automatically convert all source `Bottle` annotations to `Clear Plastic Bottle`.
- Do not delete or modify source images or annotations as a result of this preliminary review.
- Do not include the reviewed source data in training until broader annotation suitability and group-level split checks are completed.

## 7. Next steps

1. Expand the visual audit to a larger sample of bottle-positive images across recording groups.
2. Review ambiguous cases using full-resolution images and, where useful, object crops.
3. Establish explicit inclusion and exclusion criteria for the target class.
4. Create a documented per-image review manifest before any dataset conversion.
5. Preserve recording groups when designing independent train, validation, and test splits.

## 8. Reproducibility references

- Annotation file: `data/raw/pLitterStreet/extracted/annotations/10_class_splits/annotations_all.json`
- Sample script: `scripts/extract_plitterstreet_bottle_sample_grouped.py`
- Sample output directory: `data/processed/plitterstreet_bottle_sample_grouped/`
- Contact sheet: `bottle_contact_sheet.jpg`
- Sample manifest: `sample_manifest.json`
