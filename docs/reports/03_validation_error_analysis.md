# Stage 03 — Validation Error Analysis

**Date:** 2026-11-28
**Status:** Preliminary validation error analysis completed
**Dataset:** LitterPicker_2class_v1
**Model:** YOLOv8s, continued training checkpoint, best epoch 57
**Validation split:** 291 images, 97 annotated instances

## 1. Purpose

This stage investigates validation errors of the selected YOLOv8s baseline. The analysis covers the official Ultralytics validation metrics, confusion matrix, exported predictions, and visual review of representative error cases.

The purpose is to identify recurring error patterns and limitations before changing the dataset or starting further training.

## 2. Reference model performance

The original validation recheck, without a manually fixed confidence threshold, reproduced the following metrics:

| Metric | Overall |
|---|---:|
| Precision | 0.467 |
| Recall | 0.298 |
| mAP@0.5 | 0.293 |
| mAP@0.5:0.95 | 0.214 |

Per-class results:

| Class | Images | Instances | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---:|---:|---:|---:|---:|---:|
| Clear Plastic Bottle | 37 | 51 | 0.401 | 0.314 | 0.269 | 0.202 |
| Drink Can | 31 | 46 | 0.533 | 0.283 | 0.317 | 0.227 |

These remain the reference baseline metrics for this stage.

## 3. Fixed-confidence diagnostic

The F1 curve analysis identified an approximate shared confidence operating point:

- Confidence: 0.247247
- Mean F1: 0.363067

A separate validation run was performed using `conf=0.24725`. Its reported metrics were:

| Metric | Fixed-confidence run |
|---|---:|
| Precision | 0.466 |
| Recall | 0.287 |
| mAP@0.5 | 0.207 |
| mAP@0.5:0.95 | 0.162 |

This run was used to inspect the confusion matrix at a fixed operating threshold. Its mAP values are not substituted for the original baseline mAP values because applying a fixed confidence threshold filters predictions before the precision-recall evaluation.

## 4. Official confusion matrix

The official Ultralytics confusion matrix from the fixed-confidence validation run is:

Rows represent predicted classes; columns represent true classes.

| Predicted / True | Clear Plastic Bottle | Drink Can | Background |
|---|---:|---:|---:|
| Clear Plastic Bottle | 16 | 2 | 21 |
| Drink Can | 0 | 12 | 11 |
| Background | 35 | 32 | 0 |

Matrix-derived class results:

| Class | TP | FP | FN | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Clear Plastic Bottle | 16 | 23 | 35 | 0.410 | 0.314 |
| Drink Can | 12 | 11 | 34 | 0.522 | 0.261 |

The two off-diagonal instances indicate true Drink Can objects predicted as Clear Plastic Bottle. Such a class mismatch contributes to both a false positive for the predicted class and a false negative for the true class.

The matrix indicates that missed detections are a major limitation, especially for Drink Can recall.

## 5. Confusion-matrix matching behavior

The installed Ultralytics 8.4.218 implementation of `ConfusionMatrix.process_batch` was inspected.

The implementation:
- Filters detections using the configured confidence threshold.
- Uses IoU greater than 0.5 for matching in this validation configuration.
- Processes detections in descending confidence order.
- Performs greedy one-to-one matching.
- Matches boxes without requiring their predicted and true classes to agree.
- Counts a class mismatch as both a false positive and a false negative.

This explains why a class-agnostic confusion matrix can contain off-diagonal class errors.

## 6. Independent prediction export audit

Predictions were exported for all 291 validation images using the same model and a confidence threshold of 0.24725.

Observed export results:
- Images analyzed: 291
- Ground-truth instances: 97
- Prediction label files saved: 54
- Predictions counted from exported label files: 62
- Missing ground-truth label files: 0

An independent matching script was created and subsequently revised to follow the inspected Ultralytics greedy matching policy.

The revised independent audit produced:

| Predicted / True | Bottle | Can | Background |
|---|---:|---:|---:|
| Bottle | 16 | 2 | 20 |
| Can | 0 | 12 | 12 |
| Background | 35 | 32 | 0 |

The independent result agrees with the official matrix on the true-positive counts, class mismatch count, and missed ground-truth counts. One unmatched prediction is allocated to a different predicted class in the independent export than in the official validation matrix.

The official Ultralytics confusion matrix therefore remains authoritative. The independently exported prediction results are used for locating and visually reviewing cases, not for replacing official validation metrics.

Generated audit files:
- `experiments/error_analysis/automated_audit/per_image_summary.csv`
- `experiments/error_analysis/automated_audit/ground_truth_errors.csv`
- `experiments/error_analysis/automated_audit/prediction_errors.csv`
- `experiments/error_analysis/automated_audit/top_missed_cases_comparison.jpg`
- `experiments/error_analysis/automated_audit/top_false_positive_cases_comparison.jpg`

## 7. Visual error analysis

The highest-count ground-truth-side error records included:

| Image prefix | Error records |
|---|---:|
| 000014 | 11 |
| 000007 | 5 |
| 000099 | 4 |
| 000015 | 3 |
| 000074 | 3 |
| 000019 | 2 |
| 000045 | 2 |
| 000003 | 2 |

The highest-count prediction-side error records included:
- Image prefix 000047: 3 records
- Image prefix 002038: 2 records

Visual inspection of the generated comparison sheets suggests recurring difficulties in:
- Scenes containing multiple nearby waste objects.
- Small or distant objects.
- Objects partially obscured by vegetation or other background elements.
- Outdoor scenes with complex ground, water, vegetation, sand, or mixed textures.

The examples show that the model sometimes detects only part of a group of annotated objects, while other objects in the same scene remain undetected.

Some predictions in images with empty ground-truth annotations overlap visually with objects that could be waste. These are potential annotation-review cases, not confirmed annotation errors. Their class identity and annotation eligibility must be checked before changing labels.

## 8. Limitations

1. The visual review covers selected high-error examples, not every validation image.
2. The independent prediction export differs from the official confusion matrix by one prediction's class allocation.
3. No comprehensive manual annotation audit has been completed.
4. No separate quantitative robustness evaluation by lighting, occlusion, orientation, surface, or object scale has been completed.
5. The validation results do not establish generalization to unseen outdoor environments.
6. The test split remains reserved and was not used for model selection in this analysis.

## 9. Conclusions

The baseline has limited recall on both target classes. At the fixed-confidence diagnostic operating point, matrix-derived recall is approximately 0.314 for Clear Plastic Bottle and 0.261 for Drink Can.

Visual review suggests that dense scenes, small objects, and complex outdoor backgrounds are relevant error-analysis categories. These observations are descriptive; this stage does not isolate the causal contribution of each condition.

The current evidence is insufficient to claim robust outdoor performance or deployment readiness.

## 10. Next action

The next stage should prioritize a controlled manual review of high-error validation annotations, using the existing CSVs and comparison sheets. Any proposed annotation correction must be confirmed against the original image and the project class definitions before modifying the dataset.

No retraining, dataset modification, or test-set evaluation is performed as part of this stage.
