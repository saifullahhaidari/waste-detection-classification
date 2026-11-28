\# Thesis Research Progress Log



\## Project

\*\*Title:\*\* Waste Detection and Classification System Using Computer Vision and Deep Learning



\## Research Focus

1\. Outdoor Generalization

2\. Robustness to Lighting, Occlusion and Orientation



\## Stage 01 — Development Environment Setup



\*\*Status:\*\* COMPLETED



\### Completed Tasks

\- Python 3.11.9 installed.

\- Virtual environment (.venv) created.

\- PyTorch and computer vision libraries installed.

\- PyCharm configured to use the project virtual environment.

\- CUDA availability verified.

\- NVIDIA GeForce GTX 1660 SUPER detected.

\- GPU computation test successfully completed.

\- Reusable system check script created.

\- Environment versions verified.



\### Hardware

\- CPU: Intel Core i7-12700

\- RAM: Approximately 16 GB

\- GPU: NVIDIA GeForce GTX 1660 SUPER (6 GB VRAM)



\### Report

`docs/reports/01\_environment\_setup.md`



\---



\## Next Stage



Identify the available camera and establish a preliminary image acquisition protocol for outdoor waste detection.


## Phase 2 - Preliminary Camera Test

- Webcam connection through OpenCV: successful.
- Camera index tested: 0.
- Reported default resolution: 640x480 (VGA).
- Reported frame rate: approximately 29.97 FPS.
- Resolution requests tested: 640x480, 1280x720, 1920x1080, 800x600, 1024x768.
- Camera reported 640x480 for all tested resolution requests.
- Camera hardware model has not yet been identified.
- Camera image color issue (yellow appearance) has not yet been investigated.
- This is an initial technical test, not formal data collection.



## Stage 03 - Preliminary YOLOv8s Baseline Experiments

**Status:** COMPLETED (Preliminary)

### Experiments
- YOLOv8s 10-epoch baseline completed.
- YOLOv8s 30-epoch baseline completed.
- Continued training from the 30-epoch best checkpoint completed to epoch 60.
- Best checkpoint for continued training: epoch 57.
- AMP disabled throughout these experiments.
- Batch size reduced to 4 after a CUDA/cuDNN execution failure during the continued-training attempt.

### Best Validation Results
- Precision: 0.46326
- Recall: 0.29817
- mAP@0.5: 0.29286
- mAP@0.5:0.95: 0.21426

### Preliminary Conclusion
Continued training improved Precision and mAP metrics compared with the 30-epoch baseline, while Recall remained approximately unchanged.

The model is still preliminary and is not considered deployment-ready. Outdoor robustness and independent generalization have not been established.

### Report
`docs/reports/02_baseline_training_evaluation.md`

### Artifacts
`runs/detect/experiments/baseline/`

### Next Stage
Analyze validation prediction errors, confusion matrices, and dataset limitations before designing further experiments.

## 2026-11-28 — Validation error analysis

- Completed validation error analysis for the selected YOLOv8s baseline.
- Original validation reference: P=0.467, R=0.298, mAP@0.5=0.293, mAP@0.5:0.95=0.214.
- Inspected the F1 curve and used confidence 0.24725 for a separate confusion-matrix diagnostic.
- Official fixed-confidence confusion matrix: Bottle row [16, 2, 21], Can row [0, 12, 11], Background row [35, 32, 0].
- Reviewed the installed Ultralytics 8.4.218 matching implementation.
- Exported predictions for all 291 validation images and generated per-image error CSVs and visual comparison sheets.
- Visual examples suggest difficulties with dense scenes, small objects, and complex outdoor backgrounds. These observations are not a quantified robustness evaluation.
- Unmatched predictions were investigated in Stage 04; reviewed examples corresponded to non-target raw classes. Source annotation completeness has not been established.
- The independent prediction export differs from the official confusion matrix by one prediction's class allocation; official validation results remain authoritative.
- No model retraining, dataset modification, test-set evaluation, Git commit, or push was performed.
- Detailed report: `docs/reports/03_validation_error_analysis.md`.

## 2026-11-28 — Targeted annotation and label conversion audit

- Four unmatched-prediction candidates were compared with original LitterPicker labels.
- Images 000038, 000034, 000041, and 000047 contain non-target original classes; none establishes a missing Bottle or Can annotation.
- Full validation conversion audit passed: 291 images, 97 target boxes matched exactly, zero missing label files, zero box discrepancies, and 441 non-target annotations excluded.
- The audit verifies raw-to-processed label conversion, not completeness of the original source annotations.
- No dataset labels or model weights were modified.
- Detailed report: `docs/reports/04_targeted_annotation_review.md`.
