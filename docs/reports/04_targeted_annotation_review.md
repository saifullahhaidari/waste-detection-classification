# Stage 04 — Targeted Annotation and Label Conversion Audit

**Date:** 2026-11-28
**Status:** Validation label conversion audit passed
**Dataset:** LitterPicker_2class_v1
**Split:** Validation
**Images:** 291

## 1. Objective

This stage investigated unmatched model predictions that could indicate annotation omissions. Candidate images were compared against the original LitterPicker annotations. A full raw-to-processed label conversion audit was then performed over the entire validation split.

## 2. Four manually reviewed candidates

| Image prefix | Original raw annotation | Assessment |
|---|---|---|
| 000038 | Class 3: Crisp Packet | Correctly excluded; not a target class |
| 000034 | Classes 1: Cigarette and 6: Glass Bottle | Correctly excluded; not target classes |
| 000041 | Class 10: Plastic Straw | Correctly excluded; not a target class |
| 000047 | Class 7: Metal Bottle Cap | Correctly excluded; not a target class |

The model predictions on these objects are false positives for the two-class task. None of these four cases establishes a missing Bottle or Can annotation.

The earlier preliminary assessment that image 000038 might contain an omitted Clear Plastic Bottle annotation is superseded by the source-label inspection. Its original annotation identifies a Crisp Packet.

## 3. Full validation raw-to-processed audit

The original class mapping was checked against the processed two-class mapping:

- Original class 2 (Clear Plastic Bottle) -> processed class 0
- Original class 5 (Drink Can) -> processed class 1
- All other original classes are excluded.

The audit compared class IDs and all four normalized bounding-box coordinates for every target annotation.

| Audit item | Result |
|---|---:|
| Validation images | 291 |
| Missing raw or processed label files | 0 |
| Original Bottle instances | 51 |
| Original Can instances | 46 |
| Expected processed target instances | 97 |
| Processed Bottle instances | 51 |
| Processed Can instances | 46 |
| Exact target boxes matched | 97 |
| Non-target raw annotations excluded | 441 |
| Images with box discrepancies | 0 |

Coordinate comparison tolerance: 1e-6.

**Result: PASS.** All 97 target annotations in the raw validation labels were found with matching class and coordinates in the processed two-class labels. No target-label conversion discrepancy was detected.

Detailed audit output:
- `experiments/error_analysis/automated_audit/raw_processed_label_comparison.csv`
- `experiments/error_analysis/automated_audit/missing_label_files.csv`

## 4. Interpretation

The two-class conversion process is verified for the validation split. The four manually reviewed prediction-only cases were explained by non-target original classes, rather than by missing target annotations.

This audit verifies preservation and filtering of existing annotations. It does not prove that every real-world Bottle or Can in the original images was annotated by the dataset provider.

Potential incompleteness in the source annotations therefore remains a separate question and must not be inferred solely from unmatched model predictions.

## 5. Data integrity and safeguards

- No dataset labels were modified.
- No model weights were modified.
- No training or test-set evaluation was performed.
- The original and processed datasets remain unchanged.
- The test split remains reserved.

## 6. Conclusion and next stage

The validation label conversion passed the full consistency audit. The investigated prediction-only candidates did not reveal an omitted target annotation.

The next research stage should focus on controlled model-improvement experiments addressing the low validation recall, while keeping the verified dataset and reserved test split unchanged.
