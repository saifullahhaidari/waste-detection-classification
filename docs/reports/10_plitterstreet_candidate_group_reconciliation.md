# pLitterStreet Candidate-Group Count Reconciliation

**Date:** 2026-12-01  
**Status:** Counts reproduced from official split annotation JSON files; recording identity remains unverified  
**Scope:** Read-only analysis; no source data or split files changed

## Purpose

Resolve the historical discrepancy between 373 and 375 path/filename-derived candidate groups recorded in the preliminary pLitterStreet split-overlap audit.

## Inputs inspected

The local project contains the following official split annotation files under `data/raw/pLitterStreet/extracted/annotations/10_class_splits`:

- `annotations_train.json`
- `annotations_val.json`
- `annotations_test.json`
- `annotations_all.json`

The split files contain 13,064 images in total: Train 9,798, Validation 1,960, and Test 1,306.

## Findings on Mekong filenames

A direct read of `annotations_all.json` found 417 Mekong_2020 images:
- 415 filenames match the provisional `ATT<number>_` prefix pattern.
- Two filenames do not match:
  - `15827077730558065475701396371366.jpg`
  - `15815000845138764992574294229303.jpg`

Both unmatched images occur in Train; neither occurs in Validation or Test.

Per-split Mekong counts:

| Split | Mekong images | Unique ATT prefixes | Unmatched images |
|---|---:|---:|---:|
| Train | 308 | 196 | 2 |
| Validation | 59 | 53 | 0 |
| Test | 50 | 45 | 0 |
| **Total** | **417** | **294 split-level prefix counts** | **2** |

The 294 figure is the sum of per-split unique prefix counts, not the number of globally unique ATT identifiers.

## Reproduced grouping policies

A read-only Python calculation was run against the three split JSON files. The candidate-group rules were:
- Chiangrai_2021, Rangsit_2021, and Taladthai_2021: use the first directory below the region.
- Hanwella_2022, Mawanella_2022, and Ubon_2022: use the filename prefix before the final underscore-plus-numeric-suffix.
- Mekong_2020: use the `ATT<number>` prefix.
- Five-component paths: use the region and first directory below it.
- Six-component paths: use the region and recording-like directory, omitting the intermediate `FPN` component.

Two policies were compared for the two unmatched Mekong images:

### Policy A — Exclude unmatched filenames from candidate-group counts

| Membership | Groups |
|---|---:|
| Train only | 147 |
| Validation only | 17 |
| Test only | 13 |
| Train + Test only | 30 |
| Train + Validation only | 42 |
| Validation + Test only | 5 |
| Train + Validation + Test | 119 |
| **Unique groups** | **373** |

Groups represented per split: Train 338, Validation 183, Test 167. Groups present in more than one split: 196.

### Policy B — Assign each unmatched image its own filename-specific candidate group

| Membership | Groups |
|---|---:|
| Train only | 149 |
| Validation only | 17 |
| Test only | 13 |
| Train + Test only | 30 |
| Train + Validation only | 42 |
| Validation + Test only | 5 |
| Train + Validation + Test | 119 |
| **Unique groups** | **375** |

Groups represented per split: Train 340, Validation 183, Test 167. Groups present in more than one split: 196.

## Reconciliation decision

The historical 373 and 375 totals are both reproducible:
- 373 results when the two unmatched Mekong images are excluded from candidate-group counts.
- 375 results when each unmatched filename is assigned a separate provisional singleton group.

The difference is exactly two additional Train-only groups. All other membership categories and all cross-split overlap counts are unchanged.

**Recommended reporting convention:** use 375 as the inclusive count of path/filename-derived candidate groups, while explicitly identifying the two unmatched images as filename-specific singleton groups with unverified provenance. Also retain 373 as the count under the exclude-unmatched policy for historical comparability. Do not describe either policy as proof that the two images came from separate recordings.

## Interpretation and limitations

- These are candidate groups inferred from paths and filename patterns, not verified source-video or recording IDs.
- The `ATT<number>` prefix pattern is repeated and internally usable as a provisional grouping key, but its authoritative relationship to source recordings has not been established.
- The two unmatched images have no verified group relationship to each other or to an ATT-prefixed recording.
- 196 candidate groups appear in multiple official splits, including 119 in all three. This is a substantial potential group-overlap concern if the candidate identifiers correspond to shared source recordings or capture sessions.
- This does not prove confirmed video-level leakage, visual near-duplication, or the identity of source recordings.
- The official split assignments and test set remain unchanged.

## Reproducibility and integrity

The calculations were performed by reading the existing Train, Validation, and Test JSON files. No annotations, images, splits, weights, or training outputs were modified. The original 373 and 375 historical outputs should be preserved rather than silently overwritten.

## Next action

If a definitive recording-level conclusion is required, obtain an authoritative source-video manifest or metadata mapping filenames/prefixes to source recordings. Until then, describe the result as path/filename-based candidate-group overlap only.
