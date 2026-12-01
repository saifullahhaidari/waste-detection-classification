# Pilot Dataset Protocol

## 1. Research Objective

Prepare a preliminary image dataset for waste detection and classification, focusing on plastic beverage bottles and beverage cans in outdoor environments. The pilot is intended to assess camera suitability, image quality, visibility, environmental variation, and practical feasibility.

## 2. Target Classes

- Plastic beverage bottles
- Beverage cans

The project target definitions must be more specific than generic source-dataset categories. Do not automatically map generic `Bottle`, `Plastic`, or `Metal` labels to project targets.

## 3. Outdoor Surfaces

- Asphalt / paved surfaces
- Grass
- Bare soil

## 4. Environmental Conditions

- Normal lighting
- Bright lighting
- Shadow / reduced lighting

## 5. Object Variations

- Different object orientations
- Partial occlusion
- Different distances from the camera
- Different object positions within the image

## 6. Preliminary Data Collection

The pilot phase will test camera operation, image quality, object visibility, environmental variability, and feasibility of collecting images under outdoor conditions.

No final dataset size or formal data split is established. The preliminary webcam check recorded in the research log is not formal pilot image collection. Formal collection remains **not started**.

Before collection begins, record at minimum:
- date/time and collection session identifier;
- camera model and capture settings where available;
- location/site identifier at an appropriate privacy level;
- lighting/weather and surface conditions;
- target object type and visibility/occlusion conditions;
- original image filename and an immutable source copy.

## 7. Data Leakage Prevention

Images captured during the same session or containing near-identical frames should not be randomly distributed across training, validation, and test sets. Data splitting should preserve session/source groups where identifiers are reliable. If source-session identity cannot be verified, report the limitation and do not claim session-independent evaluation.

## 8. Research Axes

- Outdoor Generalization
- Robustness to Lighting, Occlusion and Orientation

## 9. Status

**Protocol draft; pilot data collection has not started.** Camera identity and a reported yellow color issue remain unresolved from the preliminary technical test. Finalize the acquisition checklist and verify the camera before formal collection.
