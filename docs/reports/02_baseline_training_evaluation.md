# Baseline Model Training and Preliminary Evaluation

## Project
Waste Detection and Classification System Using Computer Vision and Deep Learning

## Objective
Preliminary evaluation of YOLOv8s for two-class object detection:
- Class 0: Clear Plastic Bottle
- Class 1: Drink Can

The experiments are preliminary model-feasibility tests. They do not establish outdoor robustness or independent generalization.

## Dataset
- Dataset: LitterPicker 2-class version
- Training images: 1018
- Validation images: 291
- Test images: 146
- Training target instances: 334
- Validation target instances: 97 (51 bottles, 46 cans)
- Test target instances: 48 (29 bottles, 19 cans)
- Dataset version: LitterPicker_2class_v1

The test split has not been used for model selection or reported performance comparisons.

## Experimental Configuration
- Model: YOLOv8s
- Image size: 640
- Initial batch size: 8
- GPU: NVIDIA GeForce GTX 1660 SUPER, 6 GB
- AMP: Disabled
- Workers: 0
- Dataset YAML: data/processed/LitterPicker_2class_v1/data.yaml

## Experiments

### Experiment 1: 10 Epoch
- Run: yolov8s_10epoch_amp_off
- Epochs: 10
- Batch size: 8
- Precision: 0.202
- Recall: 0.0914
- mAP@0.5: 0.1135
- mAP@0.5:0.95: 0.0762

### Experiment 2: 30 Epoch
- Run: yolov8s_30epoch_amp_off
- Epochs: 30
- Batch size: 8
- Precision: 0.248
- Recall: 0.300
- mAP@0.5: 0.181
- mAP@0.5:0.95: 0.135

### Experiment 3: Continued Training
- Run: yolov8s_finetune60_from30
- Initialization: Best checkpoint from 30-epoch experiment
- Target epochs: 60
- Initial batch size: 8
- Initial training attempt encountered a CUDA/cuDNN execution error during training.
- Training resumed from last checkpoint with batch size 4.
- AMP: Disabled
- Completed: 60 epochs
- Best checkpoint: Epoch 57

#### Best Validation Metrics
- Precision: 0.46326
- Recall: 0.29817
- mAP@0.5: 0.29286
- mAP@0.5:0.95: 0.21426

#### Class-level Results
Bottle:
- Precision: 0.401
- Recall: 0.314
- mAP@0.5: 0.269
- mAP@0.5:0.95: 0.202

Can:
- Precision: 0.533
- Recall: 0.283
- mAP@0.5: 0.317
- mAP@0.5:0.95: 0.227

#### Speed
- Preprocessing: approximately 0.2 ms/image
- Inference: approximately 9.8 ms/image
- Postprocessing: approximately 0.9 ms/image

Speed measurements are preliminary and hardware/configuration dependent.

## Comparison

| Experiment | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---:|---:|---:|---:|
| 10 Epoch | 0.202 | 0.0914 | 0.1135 | 0.0762 |
| 30 Epoch | 0.248 | 0.300 | 0.181 | 0.135 |
| Continued 60 Epoch (Best Epoch 57) | 0.46326 | 0.29817 | 0.29286 | 0.21426 |

## Preliminary Interpretation
The continued-training experiment improved Precision and both mAP metrics relative to the 30-epoch baseline. Recall remained approximately unchanged.

The current model demonstrates preliminary learning capability, but its absolute detection performance remains modest. Recall is relatively low, suggesting that many target objects are not detected.

Validation data are limited in size, containing 97 target instances. Dataset capture-session independence has not yet been fully verified.

These results should not be interpreted as evidence of outdoor robustness, lighting robustness, occlusion robustness, or generalization to unseen environments.

## Limitations
- Small validation set and limited target instances.
- Capture-session/group-level leakage audit remains unresolved for the primary dataset.
- Mixed acquisition contexts.
- Outdoor robustness tests have not yet been conducted.
- Test split remains reserved.
- No comparative model study has been completed.

## Next Steps
1. Analyze confusion matrices and prediction samples.
2. Investigate dataset quality and group-level split independence.
3. Develop a controlled robustness evaluation protocol.
4. Conduct comparative experiments.
5. Select the final model without using the test split.
6. Evaluate the selected model on the reserved test split.
7. Prepare final scientific analysis and manuscript.

## Artifact Location
Training outputs are retained locally under:

runs/detect/experiments/baseline/

The model weights and raw training outputs are not included in this report's Git commit by default.
