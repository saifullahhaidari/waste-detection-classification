# SWiM3 Dataset Preliminary Audit

## Dataset
SWiM3-Dataset (GitHub repository: Burhan-Ahmed/SWiM3-Dataset)

## Split Statistics
| Split | Original labeled images |
|---|---:|
| Train | 2573 |
| Valid | 419 |
| Test | 118 |
| Total | 3110 |

## Class Image Counts
| Class | Train | Valid | Test |
|---|---:|---:|---:|
| Plastic | 1263 | 225 | 70 |
| Paper | 759 | 90 | 31 |
| Metal | 887 | 130 | 44 |

## Augmentation Statistics
| Split | Augmented images |
|---|---:|
| Train | 2419 |
| Valid | 524 |
| Test | 310 |

## Split Overlap Investigation
| Split combination | Groups |
|---|---:|
| Train only | 2770 |
| Valid only | 339 |
| Test only | 90 |
| Train + Valid | 357 |
| Train + Test | 249 |
| Valid + Test | 32 |
| Train + Valid + Test | 55 |

Groups appearing across multiple splits: 693.

All 693 multi-split groups contained augmentation variants.
No multi-split group was found with original files in multiple splits according to the filename-based check.

## Preliminary Assessment
The existing dataset split is potentially affected by data leakage due to augmented image variants appearing across different splits.

This is a filename-based investigation and does not confirm pixel-level similarity or prove leakage in every case.

The existing test split should not be accepted as an independent evaluation split without further investigation.

## Status
Preliminary audit only. Dataset suitability, class mapping, licensing, image quality, outdoor relevance, and split integrity require further investigation.
