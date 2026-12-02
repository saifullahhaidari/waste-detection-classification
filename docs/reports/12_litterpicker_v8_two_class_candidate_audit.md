# LitterPicker v8 Two-Class Candidate Dataset and Visual Audit

**Date:** 2026-12-02  
**Status:** Candidate dataset constructed and structurally audited; visual review is partial; not yet approved for model training.

## 1. Scope and dataset-version note

This report records the LitterPicker version 8 audit and the visual-review work completed on 2026-12-01 and 2026-12-02.

The supplied v8 export reports 1,457 images, split as Train 1,018, Validation 292, and Test 147. This is distinct from the earlier LitterPicker image-level duplicate audit recorded in Stage 05, which used a 1,455-image dataset layout (1,018 / 291 / 146). The two dataset snapshots must not be silently conflated; the earlier Stage 05 findings are retained as historical results for that earlier snapshot.

The supplied v8 data.yaml declares CC BY 4.0 and the source project URL:
https://universe.roboflow.com/litterpicker/litter-detection-dataset/dataset/8

The export README states that the dataset contains 1,457 images and was exported on 2026-10-17. Preserve source attribution and the declared license when redistributing derivatives.

## 2. Source class mapping and target scope

The source data.yaml declares 12 classes. The two selected target classes are:

| Source ID | Source class | Candidate ID | Candidate class |
|---:|---|---:|---|
| 2 | Clear Plastic Bottle | 0 | clear_plastic_bottle |
| 5 | Drink Can | 1 | drink_can |

Source class 6, Glass Bottle, is excluded. The project class is specifically Clear Plastic Bottle for this source; this source label does not represent every possible plastic beverage bottle. Generic source categories must not be broadened beyond their documented meaning.

## 3. Source annotation audit

### 3.1 Annotation counts in the complete v8 export

| Split | Clear Plastic Bottle | Drink Can |
|---|---:|---:|
| Train | 186 | 148 |
| Validation | 53 | 46 |
| Test | 30 | 19 |
| **Total** | **269** | **213** |

Unique images containing each class:

| Split | Bottle images | Can images | Images containing both |
|---|---:|---:|---:|
| Train | 153 | 103 | 12 |
| Validation | 38 | 31 | 6 |
| Test | 24 | 15 | 2 |

These counts describe source annotations before filtering mixed-class images.

### 3.2 Label and coordinate integrity

- Every source image had a matching label file.
- One Train label file was empty; no empty Validation or Test label files were found.
- No malformed YOLO rows were detected.
- No invalid or out-of-image normalized coordinates were detected by the audit.
- The earlier size analysis covered 203 target boxes: 84 bottle boxes and 119 can boxes.

This is a format and coordinate audit. It does not prove that all visible target or non-target objects were exhaustively annotated.

### 3.3 Co-occurring non-target classes

A substantial fraction of target-containing images also had annotated non-target classes. Counts of images containing a target plus at least one other class were:

| Split | Target-only label set | Target plus non-target labels | No target |
|---|---:|---:|---:|
| Train | 105 | 139 | 774 |
| Validation | 35 | 28 | 229 |
| Test | 19 | 18 | 110 |

Mixed images were not converted into target-only images by deleting non-target labels. They were excluded from this first candidate subset to avoid silently treating visible annotated non-target objects as background.

## 4. Two-class candidate subset

A read-only selection manifest was created at:

- data/processed/litterpicker_two_class_candidate_v1.json

A separate YOLO-format working copy was created at:

- data/processed/litterpicker_two_class_candidate_v1/

The working copy contains:

| Split | Images | Annotations |
|---|---:|---:|
| Train | 105 | 137 |
| Validation | 35 | 44 |
| Test | 19 | 22 |
| **Total** | **159** | **203** |

Class annotation counts in the selected subset:

| Split | Clear Plastic Bottle | Drink Can |
|---|---:|---:|
| Train | 50 | 87 |
| Validation | 22 | 22 |
| Test | 12 | 10 |
| **Total** | **84** | **119** |

Five images contain both target classes (four Train, one Validation, none Test). The original Train / Validation / Test assignments were preserved.

The selected image set contains only annotations from the two target classes. This is a label-filtered selection rule; it does not prove that no unannotated non-target objects are visible in the images.

## 5. Candidate dataset integrity verification

The candidate YOLO directory passed the reported audit:

- 159 image files checked with SHA-256 against their source images.
- All copied image bytes matched the source files.
- 203 labels were checked against the candidate manifest.
- Class mapping and normalized coordinates matched the manifest.
- YAML defines two classes and resolves Train, Validation, and Test image directories.
- No cross-split exact image duplicate was reported by this candidate audit.
- No errors were reported.

Original LitterPicker images and labels were not modified. The candidate directory is still marked as a candidate and has not been filtered by the subsequent human visual-review ledger.

## 6. Human visual review

### 6.1 Batch 01

- Deterministic sample: seed 42.
- 29 images: Train 16, Validation 7, Test 6.
- 45 annotations.
- The user confirmed all 29 images as visually acceptable.
- Four review positions (2, 3, 21, and 25) were noted for differing object angles/orientations, not visual defects. Position 3 had two annotation boxes, hence five annotation rows carry the orientation note.
- Final decision ledger: reports/litterpicker_visual_audit/human_visual_adjudication_batch01_v2.csv

### 6.2 Batch 02

- Deterministic sample: seed 43.
- 30 images: 10 per split.
- 34 annotations.
- Final consolidated image-level decisions:

| Split | Visually accepted | HOLD |
|---|---:|---:|
| Train | 4 | 6 |
| Validation | 3 | 7 |
| Test | 6 | 4 |
| **Total** | **13** | **17** |

The user explicitly confirmed:
- Train positions 5, 6, 9, and 10 as visually acceptable; positions 1, 2, 3, 4, 7, and 8 are HOLD.
- Validation positions 2, 8, and 10 as visually acceptable; positions 1, 3, 4, 5, 6, 7, and 9 are HOLD.
- Test positions 1, 2, 3, 4, 6, and 8 as visually acceptable; positions 5, 7, 9, and 10 are HOLD.

Final consolidated ledger:
reports/litterpicker_visual_audit/batch02/human_visual_adjudication_batch02_consolidated_v4.csv

### 6.3 Master visual audit register

The master register was created at:
reports/litterpicker_visual_audit/litterpicker_visual_audit_master_v1.csv

Current status across the 159-image candidate:

| Status | Images | Annotations |
|---|---:|---:|
| Visually accepted by user | 42 | 59 |
| HOLD / user-reported issue | 17 | 20 |
| Not visually reviewed | 100 | 124 |
| **Total** | **159** | **203** |

Per-split image counts:

| Split | Accepted | HOLD | Not visually reviewed |
|---|---:|---:|---:|
| Train | 20 | 6 | 79 |
| Validation | 10 | 7 | 18 |
| Test | 12 | 4 | 3 |

The 17 HOLD images remain in the source and candidate records for traceability but must be excluded from the current positive training set. The 100 unreviewed images are not approved positives. Visual acceptance is a human image-level judgment, not proof of annotation completeness or absence of missed objects.

The current candidate YOLO directory still contains all 159 label-filtered images. The master visual-review register has not yet been applied to build a smaller visually accepted training derivative.

## 7. pLitterStreet visual adjudication update

The pLitterStreet Manifest v3 was created from Manifest v2, retaining 33 records and all 21 pre-existing human_review records. It added 13 annotation-level decisions across samples 01–12.

Record-level counts in Manifest v3:

- 7 ACCEPTED_FOR_TRAINING_CANDIDATE
- 5 HOLD_PENDING_CLASS_VERIFICATION
- 21 HOLD_PENDING_ADJUDICATION

For samples 04–08, the user reported no visual issue; target-class eligibility remains pending class verification. Other newly reviewed samples remain on hold. The v3 audit passed with zero errors; source image identity, annotation IDs, bounding boxes, and all historical human-review records were preserved.

The pLitterStreet source images archive was downloaded and its MD5 matched the official expected value. The extracted image set contained 15,138 files. Seven previously adjudicated source images were confirmed readable and their dimensions matched the source metadata.

## 8. GPU / model execution preflight

The current Windows environment reported:

- Python 3.11.9
- PyTorch 2.11.0+cu126
- Ultralytics 8.4.218
- CUDA 12.6 available
- NVIDIA GeForce GTX 1660 SUPER, 6 GB VRAM

The pretrained YOLOv8n checkpoint was downloaded and loaded successfully. A single-image inference call using device 0 and imgsz 640 completed without an execution error. Detection count was zero on that one image. This is only an execution preflight; it is not a trained project baseline, a dataset evaluation, or evidence of detection performance. No training on the new two-class candidate was performed.

A 640-versus-960 input-size comparison was proposed from the box-size analysis but has not been run.

## 9. Current decision and next steps

**Do not describe the LitterPicker v8 candidate as a final training-ready dataset yet.**

Before training:
1. Finish visual review of the remaining 100 candidate images, without re-reviewing the 42 accepted or 17 HOLD images.
2. Keep HOLD and unreviewed images out of positive training labels.
3. Inspect the accepted-image subset for any remaining visible-but-unannotated objects; label filtering alone cannot detect these.
4. Construct a versioned, visually accepted derivative while preserving the source split assignments.
5. Reassess whether the small accepted Validation and Test subsets are adequate for meaningful evaluation. Do not use a small reviewed subset to claim robust generalization.
6. Keep Clear Plastic Bottle and Drink Can class definitions explicit; do not broaden Clear Plastic Bottle into all plastic bottles.
7. Only then run a controlled YOLOv8n baseline and record the exact configuration, seed, metrics, and artifacts.

No source images, source labels, official splits, or existing model weights were modified by these audits. Raw datasets and large image archives should remain outside Git; version small manifests, review ledgers, scripts, and reports instead.
