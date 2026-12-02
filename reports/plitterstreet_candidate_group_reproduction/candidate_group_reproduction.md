# pLitterStreet Candidate-Group Reproduction

Read-only reproduction from official Train/Validation/Test JSON files.
Candidate groups are path/filename-derived, not verified recording IDs.

| Metric | Exclude unmatched | Singleton unmatched |
|---|---:|---:|
| Unique candidate groups | 373 | 375 |
| Groups in multiple splits | 196 | 196 |

## Groups per split

| Split | Exclude unmatched | Singleton unmatched |
|---|---:|---:|
| train | 338 | 340 |
| val | 183 | 183 |
| test | 167 | 167 |

## Membership counts

| Membership | Exclude unmatched | Singleton unmatched |
|---|---:|---:|
| test | 13 | 13 |
| train | 147 | 149 |
| train+test | 30 | 30 |
| train+val | 42 | 42 |
| train+val+test | 119 | 119 |
| val | 17 | 17 |
| val+test | 5 | 5 |

## Unmatched Mekong filenames

- `15815000845138764992574294229303.jpg`
- `15827077730558065475701396371366.jpg`

## Integrity notes

- No source images, annotations, split assignments, or weights were modified.
- The exclude policy omits Mekong images without an ATT prefix.
- The singleton policy assigns each unmatched filename its own candidate group.
- Candidate-group overlap is not proof of recording-level leakage.
