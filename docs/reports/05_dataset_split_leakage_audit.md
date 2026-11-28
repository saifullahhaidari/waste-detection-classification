# Stage 05 — Dataset Split Leakage Audit

## Objective
Audit the processed LitterPicker two-class dataset for exact and perceptual near-duplicate images across train, validation, and test splits.

## Dataset scope
- Dataset: `data/processed/LitterPicker_2class_v1`
- Train: 1018 images
- Validation: 291 images
- Test: 146 images
- Total hashed images: 1455

## Methods and results

### 1. Exact duplicate audit
SHA-256 hashes were calculated for processed images.

- Exact duplicate groups: 0
- Exact duplicates crossing splits: 0

### 2. Perceptual hash audit
A 64-bit pHash was calculated using grayscale images resized to 32x32 pixels and the low-frequency 8x8 DCT coefficients.

At threshold `pHash distance <= 6`:
- Same-split near-duplicate pairs: 1
- Cross-split near-duplicate pairs: 0

The same-split pair was:
- `train/images/000029_JPG_jpg.rf.c5e5b521c1429dc341ab31299255d2e7.jpg`
- `train/images/000097_JPG_jpg.rf.5f4e2fb2c6cc8c5ae0684978af5a4698.jpg`
- Distance: 6

Visual review indicated that these images depict the same physical scene with small appearance/cropping differences. Both belong to train; this is not cross-split leakage.

At threshold `pHash distance <= 8`:
- Same-train pairs: 1
- Cross-split pairs: 1

The cross-split candidate was:
- Train: `train/images/000581_jpg.rf.d2b39649b90c0e69d96974c5f1004756.jpg`
- Test: `test/images/000031_jpg.rf.43a1fe333cec431bdde4e80baed9c574.jpg`
- Distance: 8

Visual review found different scenes, backgrounds, and waste objects. This candidate was classified as a perceptual-hash false positive, not a confirmed duplicate.

## Conclusion
No cross-split exact duplicates were found. No cross-split pHash matches were found at the primary threshold of 6. The only cross-split candidate at threshold 8 was visually reviewed and determined to be a false positive.

Therefore, no cross-split image duplication was confirmed by the methods used in this audit.

## Limitations
- Perceptual hashing is a screening method, not proof of image independence.
- The threshold is heuristic; different image transformations may evade pHash matching.
- Visual review covered the identified cross-split candidate, not every possible relationship between images.
- Capture-session, source-video, photographer, and collection-location metadata have not been verified.
- This audit does not establish that train, validation, and test are independent at the capture-session or source level.

## Data handling decision
No images were deleted or moved as a result of this audit. The original train, validation, and test assignments remain unchanged.

## Recommended next verification
If source metadata or collection records are available, perform a group/session-level split audit before making a stronger claim about dataset independence.
