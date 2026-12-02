# pLitterStreet Candidate-Group Reproduction

**Date:** 2026-12-01
**Status:** HISTORICAL COUNTS REPRODUCED; PER-IMAGE GROUP IDENTITY AND SOURCE-RECORDING IDENTITY NOT INDEPENDENTLY VERIFIED

## Purpose

Reproduce the historical 373-versus-375 pLitterStreet candidate-group counts using the official Train, Validation, and Test annotation JSON files. This is a read-only audit. Candidate groups are inferred from paths and filenames; they are not verified recording or video IDs.

## Inputs and implementation

The reproduction script is `scripts/reproduce_plitterstreet_candidate_groups.py`. It reads:

- `data/raw/pLitterStreet/extracted/annotations/10_class_splits/annotations_train.json`
- `data/raw/pLitterStreet/extracted/annotations/10_class_splits/annotations_val.json`
- `data/raw/pLitterStreet/extracted/annotations/10_class_splits/annotations_test.json`

The script evaluates two treatments for Mekong filenames that do not match the provisional `ATT<number>_` pattern:

1. **Exclude:** omit the two unmatched images from candidate-group counting.
2. **Singleton:** assign each unmatched filename its own filename-specific candidate group.

## Reproduced results

| Metric | Exclude unmatched | Singleton unmatched |
|---|---:|---:|
| Unique candidate groups | 373 | 375 |
| Train groups | 338 | 340 |
| Validation groups | 183 | 183 |
| Test groups | 167 | 167 |
| Groups in multiple splits | 196 | 196 |

Membership counts:

| Membership | Exclude unmatched | Singleton unmatched |
|---|---:|---:|
| Train only | 147 | 149 |
| Validation only | 17 | 17 |
| Test only | 13 | 13 |
| Train + Validation | 42 | 42 |
| Train + Test | 30 | 30 |
| Validation + Test | 5 | 5 |
| All three splits | 119 | 119 |

The two unmatched Mekong filenames are:

- `15815000845138764992574294229303.jpg`
- `15827077730558065475701396371366.jpg`

Both are Train-only. Mekong contains 417 images in the combined annotation set: 415 with the provisional ATT prefix and two unmatched.

## Regression checks

The reproduction output was checked against the expected totals for both policies, the two exact unmatched filenames, and the absence of unresolved paths. All checks passed.

Machine-readable and concise generated outputs are retained at:

- `reports/plitterstreet_candidate_group_reproduction/candidate_group_reproduction.json`
- `reports/plitterstreet_candidate_group_reproduction/candidate_group_reproduction.md`

## Interpretation and limitations

The two historical totals are now reproducible under the two explicitly stated unmatched-file policies. The difference is exactly two Train-only singleton groups; all other membership counts are unchanged.

Matching aggregate counts does **not**, by itself, prove that every individual image has been assigned to the historically intended candidate group. The grouping remains path/filename-derived, and the source does not establish authoritative recording/session identity. Therefore:

- Do not call these groups verified recording sessions or video IDs.
- Treat the 196 multi-split groups as potential group-leakage concerns, not proof of recording-level leakage.
- Retain 375 as the inclusive reporting convention, with the two unmatched filenames explicitly flagged as unverified singleton candidates.
- Retain 373 as the exclude-unmatched alternative for historical comparison.
- Do not modify official split assignments, source annotations, source images, or model weights on the basis of this audit.

## Integrity

This reproduction was read-only with respect to source images, annotations, official split assignments, and model weights.
